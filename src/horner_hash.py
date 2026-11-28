import html


def render_horner_calculation(key, bucket_count):
    value = 0
    steps = []
    for character in key:
        character_code = ord(character)
        next_value = (value * 31 + character_code) % bucket_count
        steps.append(
            f"<li><code>{html.escape(character)}</code> (字符码 {character_code}): "
            f"({value} * 31 + {character_code}) % {bucket_count} = {next_value}</li>"
        )
        value = next_value

    return (
        '<details class="hash-calculation">'
        "<summary>Horner 哈希计算过程</summary>"
        f"<ol>{''.join(steps)}</ol>"
        f"<p>初始值 0，桶数 {bucket_count}，结果 {value}</p>"
        "</details>"
    )
