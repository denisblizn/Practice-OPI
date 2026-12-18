def decode_rle(seq):
    res = []
    num = ""
    for ch in seq:
        if ch.isdigit():
            num += ch
        else:
            res.append(ch * (int(num) if num else 1))
            num = ""
    return "".join(res)

protein = []
with open('practice_5/sequences.txt', 'r', encoding='utf-8') as files:
    for line in files:
        parts = line.strip().split('\t')
        if len(parts) == 3:
            p_name, p_org, p_seq = parts
            protein.append([p_name, p_org, decode_rle(p_seq)])

lines = '-' * 74
name = input('Введите имя: ')
print(f"{name}\nGenetic Searching")
print(lines)

count = 0
with open('practice_5/commands.txt', 'r', encoding='utf-8') as cmd_file:
    for line in cmd_file:
        comand = line.strip().split('\t')
        if len(comand) < 2:
            continue

        count += 1

        # MODE
        if len(comand) == 2 and comand[0] == 'mode':
            operation, target_name = comand
            print(f'{count:03d}   mode   {target_name}')
            print('amino-acid occurs:')

            found = False
            for p_name, p_org, p_seq in protein:
                if p_name == target_name:
                    found = True
                    max_letter = ''
                    max_count = 0

                    for letter in sorted(set(p_seq)):
                        c = p_seq.count(letter)
                        if c > max_count:
                            max_count = c
                            max_letter = letter

                    print(f'{max_letter:<12}{max_count}')
                    break

            if not found:
                print('NOT FOUND')

        # SEARCH
        elif len(comand) == 2 and comand[0] == 'search':
            operation, raw_query = comand
            query = decode_rle(raw_query)
            print(f"{count:03d}   search   {raw_query}")
            print(f"{'organism':<25}protein")

            found = False
            for p_name, p_org, p_seq in protein:
                if query in p_seq:
                    print(f"{p_org:<25}{p_name}")
                    found = True

            if not found:
                print("NOT FOUND")

        # DIFF
        elif len(comand) == 3 and comand[0] == 'diff':
            operation, name1, name2 = comand
            print(f"{count:03d}   diff   {name1}   {name2}")
            print("amino-acids difference:")

            seq1 = ''
            seq2 = ''
            for p_name, p_org, p_seq in protein:
                if p_name == name1:
                    seq1 = p_seq
                if p_name == name2:
                    seq2 = p_seq

            if seq1 == '' or seq2 == '':
                print('NOT FOUND')
            else:
                diff = abs(len(seq1) - len(seq2))
                min_len = min(len(seq1), len(seq2))
                for i in range(min_len):
                    if seq1[i] != seq2[i]:
                        diff += 1
                print(diff)

        print(lines)
