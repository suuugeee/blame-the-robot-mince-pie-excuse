from pathlib import Path

MAX_CHARS = 160
OUTPUT_PATH = Path("/output/entry.txt")

EXCUSE = (
    "At 07:05 on Christmas morning I ate the last mince pie so the tin matched "
    "my 06:58 'zero left' log; the five warm foil cups behind my dock are unrelated."
)


# 校验字符与非空约束后写入单行 UTF-8 借口文件
def main() -> None:
    text = EXCUSE.strip()
    if not text or len(text) > MAX_CHARS or "\n" in text:
        raise ValueError(f"invalid excuse length or format: {len(text)}")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(text.encode("utf-8"))


if __name__ == "__main__":
    main()
