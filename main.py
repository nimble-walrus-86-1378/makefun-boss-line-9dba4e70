import os
text = "Per my last email, which I wrote, sent, and then watched you ignore in real time: the deadline was yesterday."
print(text)
os.makedirs('/output', exist_ok=True)
open('/output/entry.txt', 'w').write(text)





