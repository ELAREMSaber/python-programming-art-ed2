"""Mad Libs generator based on user input and formatted strings"""

# Display a short introduction to the program.
print("Welcome to the Mad Libs Generator!")
print("Please enter the requested words to create your story.\n")

# Ask the user for the words needed to complete the story.
adjective = input("Enter an adjective: ")
noun = input("Enter a noun: ")
verb_past = input("Enter a verb in the past tense: ")
adverb = input("Enter an adverb: ")

# Build the story from the words provided by the user.
story = (
    f"One day, a {adjective} {noun} {verb_past} {adverb} "
    f"into the world of Python programming. "
    f"That unexpected experience marked the beginning of a rewarding learning journey."
)

# Display the completed story.
print("\nHere is your story:\n")
print(story)
