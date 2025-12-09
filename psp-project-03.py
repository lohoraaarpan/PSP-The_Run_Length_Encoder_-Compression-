raw = input()
encoded = ""
i = 0
while i < len(raw):
    count = 1
    while i + 1 < len(raw) and raw[i] == raw[i + 1]:
        count += 1
        i += 1
    encoded += str(count) + raw[i]
    i += 1
print("Encoded string:", encoded)


