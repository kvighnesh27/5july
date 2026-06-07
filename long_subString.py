def find_longest_substring(s):
    # Dictionary to store the last seen index of each character
    char_index_map = {}
    left = 0
    max_length = 0
    longest_sub = ""

    for right in range(len(s)):
        current_char = s[right]

        # If we've seen the character AND it is inside our current window,
        # we must shrink the window by moving the 'left' pointer
        if current_char in char_index_map and char_index_map[current_char] >= left:
            left = char_index_map[current_char] + 1

        # Update the character's most recent index
        char_index_map[current_char] = right

        # Check if we have found a new maximum length
        current_window_size = right - left + 1
        if current_window_size > max_length:
            max_length = current_window_size
            # Slice the string to keep track of the actual substring
            longest_sub = s[left:right + 1]

    return longest_sub, max_length

# --- Test Cases ---
test_strings = ["abcabcbb", "bbbbb", "pwwkew"]

for text in test_strings:
    substring, length = find_longest_substring(text)
    print(f"String: '{text}'")
    print(f"Longest Substring: '{substring}' (Length: {length})\n")