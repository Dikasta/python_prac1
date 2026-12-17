# print text data from sepacific line

from itertools import chain

def process(line):
  cleaned = line.strip()
  if cleaned and not cleaned.startswith("#"): # start with method understandable
    print(cleaned)

def read_file_lines(path):
  with open(path, encoding="utf-8") as handle:
    yield from handle

from itertools import chain

paths = ["part1.txt", "part2.txt"]
for line in chain.from_iterable(read_file_lines(p) for p in paths):
  process(line)

#case1 :["part1.txt", "part2.txt"]
# case2 :
# paths = ["a.log", "b.log"]
# all_lines = chain.from_iterable(read_lines(p) for p in paths)
#case3:
# from itertools import chain
#
# chunks = [[1, 2], [3], [4, 5]]
# print(list(chain.from_iterable(chunks)))
# # [1, 2, 3, 4, 5]

#itertools.chain.from_iterable(iterable) ->flattens one level of a nested iterable lazily, pulling items one at a time without building a new list in memory.

#===========================================
# learn encoding and decoding
#case1:
# Encodes str -> UTF-8 bytes when writing
with open("out.txt", "w", encoding="utf-8") as f:
  f.write("Hello, café")

# Decodes UTF-8 bytes -> str when reading
with open("out.txt", "r", encoding="utf-8") as f:
  text = f.read()

#case2:
# Explicit decode from binary read
with open("data.bin", "rb") as f:  #rb => read binary
  raw_bytes = f.read()
text = raw_bytes.decode("utf-8", errors="replace")

# Explicit encode for binary write
with open("out.bin", "wb") as f:  # wb => write binary
  f.write(text.encode("utf-8"))

#===============================================================
