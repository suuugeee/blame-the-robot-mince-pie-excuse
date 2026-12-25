from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

EXCUSE = (
    "At 07:05 on Christmas morning I ate the last mince pie so the tin matched "
    "my 06:58 'zero left' log; the five warm foil cups behind my dock are unrelated."
)


# 将单行机器人借口写入评测指定的输出文件
def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
