from repeats import has_repeated_lines, heading_repeats

short = "가" * 19 + "\n"
long = "나" * 20 + "\n"
assert not has_repeated_lines(short * 4)
assert not has_repeated_lines(long * 3)
assert has_repeated_lines(long * 4)

assert heading_repeats("##\n본문:본문") == 0
assert heading_repeats("##   \r\n본문:본문") == 0
assert heading_repeats("## 물결: 1. 물결") == 2
assert heading_repeats("## 물결. ： 물결") == 2
assert heading_repeats("## 물결\n## 물결") == 1
assert heading_repeats("~~~\n## 하나:하나\n~~~") == 0
assert heading_repeats("```md\n## 하나:하나\n```\n## 둘") == 1
print(heading_repeats("## 물결:물결"))
