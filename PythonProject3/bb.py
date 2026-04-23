with open('input.txt', 'r', encoding='utf-8') as f:
  j=f.read()
print(j)
with open('output.txt', 'w', encoding='utf-8') as f:
 f.write(j)