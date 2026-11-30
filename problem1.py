def string_to_char_dict(string):
  """
  takes a string of text and returns a dictionary mapping each unique character to the number of times it appears

  >>> string_to_char_dict("aaaaaa")
  {'a': 6}
  >>> string_to_char_dict("abaaaab")
  {'a': 5, 'b': 2}
  >>> string_to_char_dict("aabbaabb")
  {'a' : 4, 'b' :4}
  """
num_of_letters={}
for i in string:
  if i in amt_of_letters:
    num_of_letters[i]+=1
  else:
    num_of_letters[i]=1
return num_of_letters
