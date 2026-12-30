
from pathlib import Path
import random

random.seed(42)

# Letter patterns
letters = {
    "E": ["111", "100", "111", "100", "111"],
    "N": ["1001", "1101", "1011", "1001", "1001"],
    "T": ["111", "010", "010", "010", "010"],
    "R": ["110", "101", "110", "101", "101"],
    "O": ["111", "101", "101", "101", "111"],
    "A": ["010", "101", "111", "101", "101"],
    "C": ["111", "100", "100", "100", "111"],
    "K": ["101", "101", "110", "101", "101"],
}

word = "ENTEROTRACK"

pattern = [
    "0".join(letters[letter][row] for letter in word)
    for row in range(5)
]

columns = 52
offset = (columns - len(pattern[0])) // 2

# SVG and color scheme
svg = ['''
<svg xmlns="http://www.w3.org/2000/svg"
     viewBox="0 0 790 163">

<style>
    text {
        font-family: -apple-system, BlinkMacSystemFont,
                     "Segoe UI", sans-serif;
        fill: #9198a1;
        font-size: 11px;
    }

    .border {
        stroke: #30363d;
        fill: #0d1117;
    }

    .level0 { fill: #151b23; }
    .level1 { fill: #17351e; }
    .level2 { fill: #295c2d; }
    .level3 { fill: #408740; }
    .level4 { fill: #58AF58; }
</style>

<rect x="1" y="1" width="788" height="161"
      rx="7" class="border"/>
''']

# Month labels
months = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
]

for i, month in enumerate(months):
    svg.append(
        f'<text x="{38 + i * 62}" y="23">{month}</text>'
    )

# Weekday labels
for row, day in [(1, "Mon"), (3, "Wed"), (5, "Fri")]:
    svg.append(
        f'<text x="8" y="{40 + row * 14}">{day}</text>'
    )

# Contribution squares
for row in range(7):
    for col in range(columns):

        active = (
            1 <= row <= 5
            and 0 <= col - offset < len(pattern[0])
            and pattern[row - 1][col - offset] == "1"
        )

        if active:
            level = 4
        else:
            level = random.choices(
                [0, 1, 2], weights=[78, 21, 1]
            )[0]

        svg.append(
            f'<rect x="{38 + col * 14}" '
            f'y="{30 + row * 14}" '
            f'width="11" height="11" rx="2" '
            f'class="level{level}"/>'
        )

# Footer
svg.append(
    '<text x="38" y="145">'
    'EnteroTrack · Development &amp; Technology'
    '</text>'
)

# Contribution legend
svg.append('<text x="630" y="145">Less</text>')

for level in range(5):
    svg.append(
        f'<rect x="{660 + level * 14}" y="135" '
        f'width="11" height="11" rx="2" '
        f'class="level{level}"/>'
    )

svg.append('<text x="735" y="145">More</text>')

# Close SVG
svg.append('</svg>')

# Save banner
Path("profile").mkdir(exist_ok=True)
Path("profile/banner.svg").write_text("\n".join(svg))

print("Banner generated successfully.")
