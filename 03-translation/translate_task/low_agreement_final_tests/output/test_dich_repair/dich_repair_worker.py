"""Dịch Hán-Việt; giữ ranh giới trang, kiểm soát VRAM và lưu sau từng batch."""
from __future__ import annotations

import argparse
import gc
import json
import re
import time
import unicodedata
from pathlib import Path


def make_chunks(text: str, n: int, context_chars: int = 64) -> list[dict]:
    """Chia theo trang gốc; ưu tiên kết câu thay vì wrap dòng OCR; không mất ký tự."""
    if n < 32 or context_chars < 0:
        raise ValueError("CHUNK_CHARS >= 32; CONTEXT_CHARS >= 0")
    chunks = []
    # Một dòng trống trong TXT này tương ứng một ranh giới trang PDF.
    for page_no, raw in enumerate(re.split(r"\n[ \t]*\n", text.replace("\r\n", "\n")), 1):
        page = "\n".join(line.strip() for line in raw.splitlines()).strip()
        if not page:
            continue
        start, part = 0, 0
        while start < len(page):
            end = min(start + n, len(page))
            if end < len(page):
                lower = start + max(32, int(n * 0.60))
                # Câu Hán OCR ở đây thường dùng dấu 。; xuống dòng chỉ do dàn trang.
                stops = [start + m.end() for m in re.finditer(r"[。！？!?；;]", page[start:end])
                         if start + m.end() >= lower]
                if stops:
                    end = stops[-1]
                else:
                    # Nếu dấu kết câu chỉ cách <= 80 ký tự, cho đoạn dài hơn một ít.
                    ahead = page[end:min(len(page), end + min(80, n // 3))]
                    m = re.search(r"[。！？!?；;]", ahead)
                    if m:
                        end += m.end()
                    else:
                        # Khi câu quá dài, ưu tiên ngắt ở dấu phẩy trước khi dùng wrap dòng.
                        comma = page.rfind(",", lower, end)
                        newline = page.rfind("\n", lower, end)
                        if comma >= 0:
                            end = comma + 1
                        elif newline >= 0:
                            end = newline + 1
            if end <= start:
                raise RuntimeError("Không tìm được vị trí chia đoạn hợp lệ")
            chunks.append({"page": page_no, "part": part, "zh": page[start:end],
                           "before": page[max(0, start - context_chars):start],
                           "after": page[end:end + context_chars]})
            start, part = end, part + 1
    return chunks


def read_results(out: Path, run_id: str) -> dict[str, dict]:
    records = {}
    for f in sorted(out.glob("dich_shard*.jsonl")):
        for line in f.read_text(encoding="utf-8", errors="replace").splitlines():
            try:
                rec = json.loads(line)
                if rec.get("run_id") == run_id and isinstance(rec.get("vi"), str):
                    prior = records.get(rec["id"])
                    # Shard phiên trước được đọc sau shard mới theo thứ tự tên file.
                    # Không để lỗi cũ ghi đè bản đã dịch lại thành công.
                    if prior is None or (usable(rec) and not usable(prior)) or (
                        usable(rec) == usable(prior)
                        and rec.get("saved_at", 0) >= prior.get("saved_at", 0)
                    ):
                        records[rec["id"]] = rec
            except (ValueError, KeyError, TypeError):
                continue
    return records


# Đây là kiểm tra định dạng/ngôn ngữ theo heuristic, không phải chấm đúng nghĩa.
BLOCKING_FLAGS = {"empty", "hit_max", "timed_out", "han_outside_uncertainty_marker",
                  "not_vietnamese", "possible_commentary", "excessive_uncertainty", "too_short"}
HAN = re.compile(r"[\u3400-\u9fff\uf900-\ufaff\U00020000-\U000323af]")
VI_WORDS = {"huyệt", "trị", "vị", "thuốc", "thảo", "khương", "tiền", "lượng", "phân",
            "nước", "uống", "sắc", "đau", "sốt", "ho", "cam", "sâm", "và", "của",
            "dùng", "một", "hai", "với", "chứng", "phương", "mục", "lục", "tựa"}


def review_flags(vi: str, hit_max: bool = False, timed_out: bool = False) -> list[str]:
    vi = unicodedata.normalize("NFC", vi)
    flags = []
    if not vi.strip():
        return ["empty"] + (["hit_max"] if hit_max else []) + (["timed_out"] if timed_out else [])
    if hit_max:
        flags.append("hit_max")
    if timed_out:
        flags.append("timed_out")
    if "[không rõ" in vi.lower():
        flags.append("uncertain_source")
    # Không dùng tiếng Việt của nhãn [không rõ: ...] để chứng minh bản dịch có tiếng Việt.
    outside = re.sub(r"\[không rõ[^\]]*\]", "", vi, flags=re.I)
    if HAN.search(outside):
        flags.append("han_outside_uncertainty_marker")
    words = re.findall(r"[^\W\d_]+", outside.lower())
    accented_vi = re.search(r"[ăâđêôơưĂÂĐÊÔƠƯ\u1ea0-\u1ef9]", outside)
    if not accented_vi and not (set(words) & VI_WORDS):
        flags.append("not_vietnamese")
    if re.search(r"(?i)(tôi (?:không thể|là một)|as an ai|here is|bản dịch(?: như sau)?\s*:|"
                 r"xin lỗi|dưới đây là|sau đây là|<think>|无法翻译|翻译如下)", vi):
        flags.append("possible_commentary")
    return flags


def source_flags(zh: str, vi: str) -> list[str]:
    """Chặn né dịch cả đoạn bằng nhãn không rõ hoặc vài từ tiếng Việt."""
    vi = unicodedata.normalize("NFC", vi)
    n_han = len(HAN.findall(zh))
    if not n_han:
        return []
    marked = re.findall(r"\[không rõ[^\]]*\]", vi, flags=re.I)
    flags = []
    if sum(len(HAN.findall(m)) for m in marked) > max(8, n_han * 0.25):
        flags.append("excessive_uncertainty")
    outside = re.sub(r"\[không rõ[^\]]*\]", "", vi, flags=re.I)
    words = re.findall(r"[^\W\d_]+", outside)
    if n_han >= 20 and len(words) < n_han * 0.35:
        flags.append("too_short")
    return flags


def assess_output(chunk: dict, rec: dict) -> dict:
    vi = rec.get("vi", "")
    return {**rec, "zh": chunk["zh"],
            "flags": review_flags(vi, rec.get("hit_max", False), rec.get("timed_out", False))
                     + source_flags(chunk["zh"], vi)}


def usable(rec: dict) -> bool:
    flags = review_flags(rec.get("vi", ""), rec.get("hit_max", False), rec.get("timed_out", False))
    flags += source_flags(rec.get("zh", ""), rec.get("vi", ""))
    return not (BLOCKING_FLAGS & set(flags))


def decode_result(tok, seq: list[int], eos_ids: set[int], max_new: int,
                  deadline_reached: bool = False) -> dict:
    first_eos = next((j for j, token in enumerate(seq) if token in eos_ids), None)
    content = seq if first_eos is None else seq[:first_eos]
    hit_max = first_eos is None and len(seq) >= max_new
    timed_out = first_eos is None and deadline_reached
    vi = tok.decode(content, skip_special_tokens=True).strip()
    return {"vi": vi, "hit_max": hit_max, "timed_out": timed_out, "tokens": len(content),
            "flags": review_flags(vi, hit_max, timed_out)}


def translate_with_retry(chunk, first, generate, pr, deadline, accept=None):
    """Giữ cả hai lần thử để chẩn đoán; không ghi đè bản tốt bằng bản lỗi."""
    accept = accept or usable
    first = assess_output(chunk, first)
    attempts = [dict(first)]
    rec = first
    if not accept(first) and time.time() < deadline:
        retry = assess_output(chunk, generate([chunk], pr["retry_max_new_tokens"], retry=True)[0])
        attempts.append(dict(retry))
        if accept(retry) or (not usable(first) and usable(retry)):
            rec = retry
    return {**rec, "attempts": attempts}


def select_tasks(chunks: list[dict], done: dict, limit: int | None) -> list[dict]:
    """LIMIT là tổng toàn phiên; mẫu trải đều mỗi sách thay vì chỉ lấy đầu sách."""
    todo = [c for c in chunks if not usable(done.get(c["id"], {}))]
    if limit is None:
        return todo
    if limit < 1:
        raise ValueError("LIMIT phải >= 1 hoặc None")
    groups = {}
    for c in todo:
        groups.setdefault(c["book"], []).append(c)
    # Duyệt đều các vị trí 0, 1/2, 1/4, 3/4, ... để có mẫu đầu/giữa/cuối.
    queues = []
    for items in groups.values():
        order, intervals = [], [(0, len(items))]
        if items:
            order.append(items[0])
            intervals = [(1, len(items))]
        while intervals:
            lo, hi = intervals.pop(0)
            if lo >= hi:
                continue
            mid = (lo + hi) // 2
            order.append(items[mid])
            intervals.extend([(lo, mid), (mid + 1, hi)])
        queues.append(order)
    selected = []
    while len(selected) < limit and any(queues):
        for queue in queues:
            if queue and len(selected) < limit:
                selected.append(queue.pop(0))
    return selected


def make_prompt(tok, pr: dict, chunk: dict, retry: bool = False) -> str:
    if pr.get("prompt_style") == "hymt":
        terms = [f"{zh} 翻译成 {vi}" for zh, vi in pr.get("glossary", {}).items() if zh in chunk["zh"]]
        prefix = ("参考下面的翻译：\n" + "\n".join(terms) + "\n\n") if terms else ""
        instruction = ("将以下文本翻译为越南语，保留数值及原计量单位，不换算为克或毫升。药方名称须使用上方给定的越南语专有译名，不要概括改写。"
                       "不要猜测或修正OCR错误；仅无法辨认的个别字标为[không rõ: 原字]，"
                       "不要把整句放入标记。只输出译文，不要额外解释：")
        if retry:
            instruction = ("请完整翻译为越南语（Tiếng Việt），不要输出中文或只改写中文。"
                           "保留原文数值，不换算剂量，不猜测OCR错误。药方名称须保留专有译名，不要泛化。无法辨认的个别字用[không rõ: 原字]标记。只输出越南语译文：")
        user = prefix + instruction + "\n\n" + chunk["zh"]
        return tok.apply_chat_template([{"role": "user", "content": user}],
                                       tokenize=False, add_generation_prompt=False)
    user = pr["user"].format(text=chunk["zh"],
                             before="" if retry else chunk.get("before", ""),
                             after="" if retry else chunk.get("after", ""))
    if retry:
        user += ("\nLần trước chưa tạo được bản dịch tiếng Việt đầy đủ. "
                 "Hãy dịch lại toàn bộ nguồn ở trên bằng tiếng Việt có dấu. "
                 "Không trả lời bằng chữ Hán/tiếng Anh, không giải thích, không bỏ ý.")
    messages = [{"role": "system", "content": pr["system"]}]
    for example in pr.get("examples", []):
        messages.extend([{"role": "user", "content": "Dịch sang tiếng Việt: " + example["zh"]},
                         {"role": "assistant", "content": example["vi"]}])
    messages.append({"role": "user", "content": user})
    return tok.apply_chat_template(messages, tokenize=False, add_generation_prompt=True,
                                   enable_thinking=False)


def encode_generation_inputs(tok, prompts, device):
    """HY-MT không nhận token_type_ids; vẫn giữ attention_mask cho batch padding."""
    enc = tok(prompts, return_tensors="pt", padding=True, add_special_tokens=False,
              return_token_type_ids=False)
    # Phòng tokenizer tùy biến vẫn trả trường này dù đã tắt ở trên.
    enc.pop("token_type_ids", None)
    return enc.to(device)


def benchmark_result(case: dict, rec: dict) -> dict:
    normalized = " ".join(unicodedata.normalize("NFC", rec.get("vi", "")).lower().split())
    missing = [group for group in case.get("concepts", []) + case.get("numbers", [])
               if not any(re.search(r"(?<!\w)" + re.escape(alias.lower()) + r"(?!\w)", normalized)
                          for alias in group)]
    rec = assess_output(case, rec)
    return {**rec, "case_id": case["id"], "book": case["book"],
            "reference": case["reference"], "missing_anchors": missing,
            "passed": usable(rec) and not missing}


def run_benchmark(generate, pr: dict, deadline: float, out: Path) -> list[dict]:
    results = []
    for case in pr["benchmark_cases"]:
        if time.time() >= deadline:
            raise TimeoutError("Hết ngân sách khi kiểm tra mẫu sách; xem benchmark_review.md.")
        print("Kiểm tra mẫu sách:", case["id"], flush=True)
        first = generate([case], 512)[0]
        rec = translate_with_retry(case, first, generate,
                                    {**pr, "retry_max_new_tokens": 768}, deadline,
                                    accept=lambda r: benchmark_result(case, r)["passed"])
        checked = benchmark_result(case, rec)
        results.append(checked)
        # Lưu sau mỗi mẫu, kể cả khi các mẫu sau lỗi hoặc hết giờ.
        (out / "translation_benchmark.json").write_text(
            json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
        lines = ["# Đối chiếu mẫu dịch", "",
                 "Mẫu tham khảo được soạn để đối chiếu, không phải kết quả model. "
                 "Từ khóa chỉ là phép sàng lọc; cần đọc soát nghĩa.", ""]
        for r in results:
            lines.extend(["## " + r["case_id"], "", "Nguồn:", "", r["zh"], "",
                          "Mẫu tham khảo:", "", r["reference"], "", "Model sinh (lần được chọn):", "",
                          r["vi"] or "[rỗng]", "", f"Đạt sàng lọc: {r['passed']}; "
                          f"cờ: {r['flags']}; thiếu từ khóa/số: {r['missing_anchors']}", ""])
        (out / "benchmark_review.md").write_text("\n".join(lines), encoding="utf-8")
        print(f"Mẫu {case['id']}: {checked['vi']} | đạt={checked['passed']}", flush=True)
    return results


def benchmark_decision(results, min_pass, selected_count, allow_preview=False):
    """Lỗi sinh/ngôn ngữ chặn mọi lượt; từ khóa yếu chỉ cho xem tối đa 8 đoạn thử."""
    total = len(results)
    language = sum(usable(r) for r in results)
    anchors = sum(bool(r["passed"]) for r in results)
    decision = "stop"
    if total and language == total:
        if anchors >= min_pass:
            decision = "continue"
        elif allow_preview and 0 < selected_count <= 8:
            decision = "preview_only"
    return {"total": total, "language_passed": language, "anchor_passed": anchors,
            "required_anchor_pass": min_pass, "decision": decision}


def clean_repair(chunk, record):
    vi = record.get("vi", "").strip()
    vi = re.sub(r"(?i)^\s*(?:bản dịch(?: như sau)?|dịch sang tiếng việt)\s*[:：]\s*", "", vi)
    if "以下為" in chunk["zh"] or "以下为" in chunk["zh"]:
        vi = re.sub(r"(?i)(?<!\w)(?:dưới đây là|sau đây là)(?!\w)", "bảng sau trình bày", vi)
    return assess_output(chunk, {**record, "vi": vi})


def repair_parts(chunk, generate, pr, deadline, size):
    parts = make_chunks(chunk["zh"], size, 0)
    if len(parts) < 2:
        return None
    results = []
    max_new = min(pr["retry_max_new_tokens"], 1024)
    for offset in range(0, len(parts), 4):
        if time.time() >= deadline:
            return None
        group = parts[offset:offset + 4]
        generated = generate(group, max_new, retry=True)
        for part, result in zip(group, generated, strict=True):
            result = clean_repair(part, result)
            if not usable(result) and time.time() < deadline:
                result = clean_repair(part, generate([part], max_new, retry=True)[0])
            if not usable(result):
                return None
            results.append(result)
    combined = assess_output(chunk, {
        "vi": "\n".join(r["vi"] for r in results),
        "hit_max": False, "timed_out": False,
        "tokens": sum(r.get("tokens", 0) for r in results),
        "repair": {"kind": "short_chunks", "chunk_size": size, "segments": len(parts)},
    })
    return combined if usable(combined) else None


def repair_translation(chunk, first, generate, pr, deadline):
    if chunk["zh"].strip() == "□":
        return assess_output(chunk, {
            "vi": "[Ký hiệu ô vuông trong OCR]", "hit_max": False, "timed_out": False,
            "tokens": 0, "repair": {"kind": "ocr_symbol_annotation"},
        })
    first = clean_repair(chunk, first)
    if usable(first):
        return first
    if time.time() < deadline:
        retry = clean_repair(chunk, generate([chunk], pr["retry_max_new_tokens"], retry=True)[0])
        if usable(retry):
            return {**retry, "repair": {"kind": "retry_full"}}
    for size in (120, 64):
        if time.time() >= deadline:
            break
        fixed = repair_parts(chunk, generate, pr, deadline, size)
        if fixed is not None:
            return fixed
    return {**first, "repair": {"kind": "unresolved"}}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--chunks", required=True)
    ap.add_argument("--config", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--deadline", type=float, required=True)
    ap.add_argument("--allow-benchmark-preview", action="store_true")
    a = ap.parse_args()
    pr = json.loads(Path(a.config).read_text(encoding="utf-8"))
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    chunks = [json.loads(line) for line in Path(a.chunks).read_text(encoding="utf-8").splitlines()
              if line.strip()]
    done = read_results(out, pr["run_id"])
    todo = [c for c in chunks if not usable(done.get(c["id"], {}))]
    if not todo or time.time() >= a.deadline:
        print("Không còn đoạn được chọn hoặc hết ngân sách.", flush=True)
        return

    import torch
    torch.manual_seed(pr.get("seed", 42))
    print("Đã import torch; đang import Transformers...", flush=True)
    from transformers import AutoModelForCausalLM, AutoTokenizer, LogitsProcessor
    print(f"Torch {torch.__version__}; CUDA {torch.version.cuda}; GPU: {torch.cuda.device_count()}", flush=True)
    if not torch.cuda.is_available() or torch.cuda.device_count() < pr["gpu_per_model"]:
        raise RuntimeError("Cấu hình này cần phiên GPU T4 x2 riêng cho dịch.")
    memory = {}
    for i in range(pr["gpu_per_model"]):
        torch.empty(1, device=f"cuda:{i}")  # khởi tạo CUDA trước khi đo phần còn trống
        free, total = torch.cuda.mem_get_info(i)
        allowance = min(int(pr["weight_memory_gib"] * 2**30), free - 2 * 2**30)
        if allowance <= 0:
            raise RuntimeError("GPU còn quá ít VRAM; dừng phiên OCR và dùng phiên dịch riêng.")
        memory[i] = allowance
        print(f"GPU {i}: trống {free / 2**30:.1f}/{total / 2**30:.1f} GiB; "
              f"ngân sách trọng số {allowance / 2**30:.1f} GiB", flush=True)
    memory["cpu"] = 0  # không tự offload CPU làm lượt dịch kéo dài ngoài dự kiến
    if sum(memory.values()) < 17 * 2**30 and not pr["load_4bit"]:
        raise RuntimeError("Không đủ khoảng trống cho 7B FP16; khởi động phiên T4 x2 sạch.")
    print("Đang nạp tokenizer...", flush=True)
    tok = AutoTokenizer.from_pretrained(a.model, local_files_only=True)
    tok.padding_side = "left"
    if tok.pad_token_id is None:
        tok.pad_token = tok.eos_token
    kw = dict(dtype=torch.float16, device_map="balanced", max_memory=memory,
              attn_implementation="sdpa", local_files_only=True)
    if pr["load_4bit"]:
        from transformers import BitsAndBytesConfig
        kw["quantization_config"] = BitsAndBytesConfig(
            load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_compute_dtype=torch.float16)
    print("Đang nạp model lên GPU...", flush=True)
    model = AutoModelForCausalLM.from_pretrained(a.model, **kw).eval()
    print("Đã nạp model. Device map:", model.hf_device_map, flush=True)
    if any(str(dev) in {"cpu", "disk"} for dev in model.hf_device_map.values()):
        raise RuntimeError("Model bị offload CPU/disk; dừng để tránh chạy quá chậm.")
    dev = model.get_input_embeddings().weight.device
    eos = model.generation_config.eos_token_id or tok.eos_token_id
    eos_ids = set(eos if isinstance(eos, list) else [eos])

    class FiniteLogits(LogitsProcessor):
        def __call__(self, input_ids, scores):
            # Không che NaN bằng token bất kỳ: dừng và thử attention eager.
            if (torch.isnan(scores).any() or torch.isposinf(scores).any()
                    or not torch.isfinite(scores).any(dim=-1).all()):
                raise FloatingPointError("Logits NaN/Inf; không thể sinh bản dịch tin cậy.")
            return scores

    attention = "sdpa"

    def generate_once(batch, max_new, retry=False):
        enc = gen = None
        try:
            prompts = [make_prompt(tok, pr, c, retry=retry) for c in batch]
            enc = encode_generation_inputs(tok, prompts, dev)
            if enc["input_ids"].shape[1] + max_new > model.config.max_position_embeddings:
                raise ValueError("Đoạn/prompt vượt context của model; không cắt bỏ đầu vào.")
            sample = {"do_sample": False}
            if pr["temperature"] > 0:
                sample = {"do_sample": True, "temperature": pr["temperature"],
                          "top_p": pr.get("top_p", 0.6), "top_k": pr.get("top_k", 20)}
            generation_deadline = min(a.deadline, time.time() + pr["generation_timeout_s"])
            if time.time() >= generation_deadline:
                raise TimeoutError("Hết ngân sách trước lượt sinh.")
            started = time.time()
            print(f"Sinh {len(batch)} đoạn, input={enc['input_ids'].shape[1]} token, "
                  f"max_new={max_new}, attention={attention}, retry={retry}", flush=True)
            with torch.inference_mode():
                gen = model.generate(**enc, max_new_tokens=max_new, use_cache=True,
                                     max_time=max(0.01, generation_deadline - time.time()),
                                     logits_processor=[FiniteLogits()],
                                     repetition_penalty=pr["repetition_penalty"],
                                     pad_token_id=tok.pad_token_id, **sample)
            sequences = gen[:, enc["input_ids"].shape[1]:].detach().cpu().tolist()
            reached = time.time() >= generation_deadline
            results = [assess_output(c, decode_result(tok, seq, eos_ids, max_new, reached))
                       for c, seq in zip(batch, sequences)]
            print(f"Sinh xong sau {time.time() - started:.1f}s; "
                  f"tokens={[r['tokens'] for r in results]}; cờ={[r['flags'] for r in results]}", flush=True)
            return results
        finally:
            del enc, gen

    def generate_batch(batch, max_new, retry=False):
        nonlocal attention
        try:
            return generate_once(batch, max_new, retry)
        except FloatingPointError:
            if attention != "sdpa" or time.time() >= a.deadline:
                raise
            gc.collect()
            torch.cuda.empty_cache()
            print("Logits không hữu hạn với SDPA; chuyển sang eager và thử lại một lần.", flush=True)
            model.set_attn_implementation("eager")
            attention = "eager"
            return generate_once(batch, max_new, retry)

    checked = run_benchmark(generate_batch, pr, a.deadline, out)
    decision = benchmark_decision(checked, pr["benchmark_min_pass"], len(todo), a.allow_benchmark_preview)
    (out / "benchmark_summary.json").write_text(
        json.dumps(decision, ensure_ascii=False, indent=2), encoding="utf-8")
    message = (f"Mẫu sách: {decision['language_passed']}/{decision['total']} sinh được tiếng Việt; "
               f"{decision['anchor_passed']}/{decision['total']} qua từ khóa/số; "
               f"chế độ={decision['decision']}.")
    print(message, flush=True)
    with (out / "benchmark_review.md").open("a", encoding="utf-8") as review:
        review.write("\n\n" + message + "\n")
    if decision["decision"] == "stop":
        raise RuntimeError("Mẫu chưa vượt kiểm tra để dịch tiếp. Xem benchmark_review.md; "
                           "LIMIT từ 1 đến 8 cho phép xem mẫu khi chỉ vướng từ khóa.")
    if decision["decision"] == "preview_only":
        print("Cần đối chiếu nghĩa: chỉ xuất tối đa 8 đoạn thử. Chưa đủ điều kiện dịch toàn bộ.", flush=True)

    batch_size = pr["batch"]
    pos = 0
    t0 = time.time()
    output_file = out / "dich_shard0.jsonl"
    # Sau khi phiên bị cắt giữa một dòng, tách dòng hỏng khỏi bản ghi mới.
    if output_file.exists() and output_file.stat().st_size:
        with output_file.open("rb") as prior:
            prior.seek(-1, 2)
            needs_newline = prior.read(1) != b"\n"
        if needs_newline:
            with output_file.open("ab") as prior:
                prior.write(b"\n")
    with output_file.open("a", encoding="utf-8") as fout:
        while pos < len(todo) and time.time() < a.deadline:
            batch = todo[pos:pos + batch_size]
            print(f"Đang dịch batch {pos + 1}-{pos + len(batch)}/{len(todo)}...", flush=True)
            try:
                result = generate_batch(batch, pr["max_new_tokens"])
            except torch.cuda.OutOfMemoryError:
                gc.collect()
                torch.cuda.empty_cache()
                if batch_size == 1:
                    raise RuntimeError("OOM ở batch=1. Giữ kết quả đã lưu; giảm CHUNK_CHARS hoặc bật 4-bit.")
                batch_size = max(1, batch_size // 2)
                print(f"Thiếu VRAM, giảm batch xuống {batch_size} và thử lại.", flush=True)
                continue
            for idx, (c, rec) in enumerate(zip(batch, result)):
                try:
                    rec = repair_translation(c, rec, generate_batch, pr, a.deadline)
                except torch.cuda.OutOfMemoryError:
                    gc.collect()
                    torch.cuda.empty_cache()
                    rec = {**rec, "retry_error": "cuda_oom"}
                result[idx] = rec
                rec.update({"id": c["id"], "run_id": pr["run_id"], "book": c["book"],
                            "page": c["page"], "part": c["part"], "saved_at": time.time()})
                fout.write(json.dumps(rec, ensure_ascii=False) + "\n")
                fout.flush()
                print(f"Đã lưu {c['book']} tr.{c['page']}; đạt={usable(rec)}, cờ={rec['flags']}: {rec['vi'][:300]}", flush=True)
            pos += len(batch)
            eta = (time.time() - t0) / pos * (len(todo) - pos) / 60
            peaks = [round(torch.cuda.max_memory_allocated(i) / 2**30, 2)
                     for i in range(pr["gpu_per_model"])]
            print(f"{pos}/{len(todo)} đoạn; còn ~{eta:.1f} phút; VRAM peak GiB={peaks}; "
                  f"cờ batch: {[r['flags'] for r in result]}", flush=True)


if __name__ == "__main__":
    main()
