def pattern_search(text, pattern):
  print("Input Text:", text, "Input Pattern:", pattern)
  for index in range(len(text)):
    print("Text Index:", index)
    match_count = 0
    for char in range(len(pattern)):
      print("Pattern Index:", char)
      if pattern[char] == text[index + char]:
        match_count += 1
      else:
        break
    if match_count == len(pattern):
      print(pattern, "found at index", index)


text = "HAYHAYNEEDLEHAYHAYHAYNEEDLEHAYHAYHAYHAYNEEDLE"
pattern = "NEEDLE"
pattern_search(text, pattern)

# New inputs to test
text2 = "SOMEMORERANDOMWORDSTOpatternSEARCHTHROUGH"
pattern2 = "pattern"
text3 = "This   still      works with    spaces"
pattern3 = "works"
text4 = "722615457824612704202682179992552072047396"
pattern4 = "42"

def pattern_search_with_replacement(text, pattern, replacement, case_sensitive=True):
  fixed_text = ""
  num_skips = 0
  for index in range(len(text)):
    
    if num_skips > 0:
      num_skips -= 1
      continue
    match_count = 0
    for char in range(len(pattern)): 
      if (case_sensitive and pattern[char] == text[index + char]) or (
        not case_sensitive and pattern[char].lower() == text[index + char].lower()
      ):
        match_count += 1
      else:
        break
    if match_count == len(pattern):
      print(pattern, "found at index", index)
      fixed_text += replacement
      num_skips = len(pattern)-1 
    else:
      fixed_text += text[index]
  
  return fixed_text