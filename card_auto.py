import csv
import secrets
from pathlib import Path


class Config:
    # 卡号固定前缀，例如最终卡号为 2026YQB0001
    CARD_PREFIX = "2026YQB"
    # 每次默认生成的会员卡数量
    DEFAULT_CARD_COUNT = 85
    # 会员卡激活后的默认有效天数
    DEFAULT_VALID_DAYS = 365
    # 卡号序列部分的位数，不足时在左侧补零
    SERIAL_NUMBER_DIGITS = 4
    # 会员卡默认归属地区
    DEFAULT_REGION = "北京"
    # 会员卡类型，留空表示不指定类型
    DEFAULT_CARD_TYPE = ""
    # 生成的 CSV 文件名称
    OUTPUT_FILENAME = "会员卡数据.csv"
    # 随机密码允许使用的字符
    ALLOWED_CHARACTERS = "123456789"
    # 每个随机密码的字符数量
    PASSWORD_LENGTH = 6
    # 第一张会员卡使用的序列号
    STARTING_SEQUENCE = 1


def generate_card_number(sequence: int, prefix: str, digits: int) -> str:
    """生成卡号。"""
    serial_number = str(sequence).zfill(digits)
    return f"{prefix}{serial_number}"


def generate_random_password() -> str:
    """生成安全随机密码。"""
    return "".join(
        secrets.choice(Config.ALLOWED_CHARACTERS)
        for _ in range(Config.PASSWORD_LENGTH)
    )


def generate_card_data(
    count: int,
    prefix: str,
    valid_days: int,
    digits: int,
    region: str,
    card_type: str,
    starting_sequence: int,
    output_filename: str,
) -> None:
    """生成会员卡数据并写入 CSV 文件。"""
    output_path = Path.home() / "Desktop" / output_filename
    with open(
        output_path,
        mode="w",
        encoding="utf-8-sig",
        newline="",
    ) as file:
        writer = csv.writer(file)
        writer.writerow([
            "会员卡卡号",
            "会员卡卡密",
            "激活有效期(天)",
            "归属地",
            "卡类型",
        ])

        for index in range(count):
            sequence = starting_sequence + index
            card_number = generate_card_number(sequence, prefix, digits)
            password = generate_random_password()

            writer.writerow([
                card_number,
                password,
                valid_days,
                region,
                card_type,
            ])

            print(
                f"{card_number}\t{password}\t"
                f"{valid_days}天\t{region}\t{card_type}"
            )

    print(
        f"成功生成 {count} 条会员卡数据，"
        f"已保存到: {output_path}"
    )


def main() -> None:
    try:
        generate_card_data(
            Config.DEFAULT_CARD_COUNT,
            Config.CARD_PREFIX,
            Config.DEFAULT_VALID_DAYS,
            Config.SERIAL_NUMBER_DIGITS,
            Config.DEFAULT_REGION,
            Config.DEFAULT_CARD_TYPE,
            Config.STARTING_SEQUENCE,
            Config.OUTPUT_FILENAME,
        )
    except OSError as error:
        print(f"生成会员卡数据失败: {error}")


if __name__ == "__main__":
    main()
