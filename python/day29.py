answers = ['a', 'b', 'a']
key = ['a', 'b', 'c']
print(sum(a == b for a, b in zip(answers, key)))
