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
#case4 

combined = list(chain([1, 2], (3, 4), "ab")) # chain is nested iterator
print(combined)  # [1, 2, 3, 4, 'a', 'b']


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





# iter is just iterator
it = iter("abcdefghij")
print(next(it))  # "a"
print(next(it))  # "b"
print(list(it))  # ["c", "d", "e", "f", "g", "h", "i", "j"]
print(list(it))  # [] — exhausted
#=======================================
#concept slice
#from itertools import islice

# islice(iterable, stop)
# islice(iterable, start, stop[, step])
# * iterable: Any iterable or iterator (list, generator, file object, range, itertools.count, etc.).
# * start: Starting index (inclusive). Defaults to 0 when omitted.
# * stop: Stopping index (exclusive), or None to slice all the way to exhaustion.
# * step: Step size (optional). Defaults to 1; must be a non-negative integer.
# Key difference from list slicing: islice consumes elements from the iterator as it advances—even skipped items before start or skipped by step are pulled and discarded from the underlying iterator. It also does not support negative indices or negative steps.
# Practical Examples
# from itertools import count, islice
#
# # count(10) is an infinite sequence: 10, 11, 12, ...
# first_five = list(islice(count(10), 5))
# print(first_five)  # [10, 11, 12, 13, 14]
# ----------
# from itertools import islice
#
# letters = iter("abcdefghij")
# # Start at index 2 ('c'), stop before index 8 ('i'), step by 2
# selected = list(islice(letters, 2, 8, 2))
# print(selected)  # ['c', 'e', 'g']
#
# ------------
# Reading a Slice of Lines from a File
# Avoid loading a massive file into memory when you only need lines 100 through 104 (0-indexed):
# Python
#
# from itertools import islice
#
# with open("app.log", encoding="utf-8") as f:
#   sample_lines = list(islice(f, 100, 105)) # print file specific lines only




#==================================================

