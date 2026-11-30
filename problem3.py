from prolem1 import string_to_char_dict
def is_permutation(string1, string2):
  """
  evaluates if two strings are permutations of eachother 

  >>> is_permutation("aaaa", "aaaa")
  True
  >>> is_permutation("aba", "aab")
  True
  >>> is_permutation("abc", "cbd")
  False
  >>> is_permutation("adc", "dca")
  True
  >>> is permutation("abd", "acb"
  False
  """
return string_to_char_dict(string1)==string_to_char_dict(string2)

