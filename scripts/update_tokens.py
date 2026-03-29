import sys

with open('scripts/tokens/tokens.json', 'r') as f:
    text = f.read()

start = text.find('"brand": {')
end = text.find('"black": {', start)

if start == -1 or end == -1:
    print("Could not find the brand or black section in tokens.json")
    sys.exit(1)

brand_text = text[start:end]

replacements = {
    '#fef3e8': '#f3e8ff',
    '#fee1c5': '#e9d5ff',
    '#fdd1a6': '#d8b4fe',
    '#fa9e41': '#c084fc',
    '#b65d05': '#a855f7',
    '#6a3703': '#9333ea',
    '#582d02': '#7e22ce',
    '#452402': '#6b21a8',
    '#301801': '#581c87',
    '#1c0e01': '#3b0764'
}

new_brand_text = brand_text
for old, new in replacements.items():
    new_brand_text = new_brand_text.replace(old, new)

new_text = text[:start] + new_brand_text + text[end:]

with open('scripts/tokens/tokens.json', 'w') as f:
    f.write(new_text)

print("Successfully updated tokens.json")
