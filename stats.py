def get_num_words(text):
  words = text.split()
  return len(words)

def get_num_character(text):
  result = {}

  for character in text:
    key = character.lower()

    if key in result:
      result[key] += 1
    else:
      result[key] = 1
  
  return result

def sort_on(items):
  return items["num"]

def get_sorted_list(dictionary):
  result = []

  for key in dictionary:
    result.append({"char": key, "num": dictionary[key]})

  result.sort(reverse=True, key=sort_on)

  return result