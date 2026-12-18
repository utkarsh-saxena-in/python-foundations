text = input("\n\nEnter A Paragraph: ")

total_characters = len(text)
characters_without_spaces = len(text.replace(" " , ""))
words = len(text.split())
total_spaces = text.count(" ")

print("\nTEXT ANALYSIS:")
print("- Total Characters: " , total_characters)
print("- Total Characters Excluding Spaces: " , characters_without_spaces)
print("- Total Words: " , words)
print("- Total Spaces: " , total_spaces)