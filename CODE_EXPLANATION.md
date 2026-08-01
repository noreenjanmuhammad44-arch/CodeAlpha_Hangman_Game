# Hangman Game - Code Explanation

## Overview
This document provides a detailed explanation of how the Hangman Game code works, line by line.

---

## Part 1: Imports and Setup

```python
import random
```
- **`import random`** brings in the random module
- This module allows us to pick random things
- We use it to select a random word from our list

```python
words = ["python", "hangman", "programming", "computer", "developer"]
```
- **`[]`** creates a LIST (container for multiple items)
- Stores 5 predefined words to choose from
- Each word is a string inside quotes

```python
secret_word = random.choice(words)
```
- **`random.choice()`** randomly picks ONE item from a list
- Picks a different word each time the game runs
- Makes the game unique every playthrough!

```python
word_length = len(secret_word)
```
- **`len()`** counts how many letters are in the word
- Example: "python" has 6 letters, so word_length = 6

---

## Part 2: Game Variables

```python
guessed_letters = []
correct_letters = []
```
- **`[]`** creates an empty LIST
- **`guessed_letters`** stores ALL letters the player guesses (right or wrong)
- **`correct_letters`** stores only CORRECT guesses (letters in the word)
- Lists allow us to add items with `.append()`

Example:
```
After guessing 'a', 'e', 'p':
guessed_letters = ['a', 'e', 'p']
correct_letters = ['e', 'p']  (if only these are correct)
```

```python
wrong_guesses = 0
max_wrong = 6
```
- **`wrong_guesses`** starts at 0 and increases with each wrong guess
- **`max_wrong`** is the maximum wrong guesses allowed (6)
- When `wrong_guesses` reaches 6, the game ends

---

## Part 3: Welcome Message

```python
print("=" * 50)
print("WELCOME TO HANGMAN GAME!")
print("=" * 50)
```
- **`print()`** displays text on screen
- **`"=" * 50`** creates a line of 50 equal signs
- Makes the game look nice and organized

```python
print(f"\nThe word has {word_length} letters.")
print(f"You have {max_wrong} wrong guesses allowed.\n")
```
- **`f"..."`** is an f-string (puts variables inside text)
- **`{word_length}`** inserts the actual number
- **`\n`** creates a new line
- Tells the player what they're up against

---

## Part 4: Main Game Loop

```python
while wrong_guesses < max_wrong:
```
- **`while`** repeats code as long as condition is TRUE
- **Condition:** `wrong_guesses < max_wrong` (less than 6)
- Loop continues until wrong_guesses reaches 6
- When wrong_guesses = 6, condition is FALSE and loop stops

---

## Part 5: Display Word Progress

```python
display = ""
for letter in secret_word:
    if letter in correct_letters:
        display += letter + " "
    else:
        display += "_ "
```

**How it works:**
1. **`display = ""`** starts with empty text
2. **`for letter in secret_word:`** loops through each letter in word
3. **`if letter in correct_letters:`** checks if this letter was guessed correctly
   - **YES** → add the actual letter: `display += letter + " "`
   - **NO** → add a blank: `display += "_ "`
4. **`+=`** means "add to the existing text"

**Example:**
```
Secret word: "python"
Correct guesses: ['p', 't']
Result display: "p _ t _ o _"
```

```python
print(f"Word: {display}")
print(f"Wrong guesses left: {max_wrong - wrong_guesses}")
print(f"Guessed letters: {guessed_letters}\n")
```
- Shows current word progress
- Shows remaining wrong guesses
- Shows all letters guessed so far
- Updates after each guess

---

## Part 6: Check if Player Won

```python
if len(correct_letters) == len(set(secret_word)):
    print("YOU WON!")
    print(f"The word was: {secret_word}")
    break
```

**How it checks:**
- **`len(correct_letters)`** = number of correct letters guessed
- **`len(set(secret_word))`** = number of unique letters in word
- **`set()`** removes duplicates from the word

Example:
```
Word: "python" has letters p, y, t, h, o, n = 6 unique letters
set("python") = {'p', 'y', 't', 'h', 'o', 'n'} = 6 items
If correct_letters has all 6 → YOU WIN! ✅
```

- **`break`** exits the while loop immediately
- Game ends with victory!

---

## Part 7: Get Player's Guess

```python
guess = input("Guess a letter: ").lower().strip()
```

**Breaks down as:**
1. **`input("Guess a letter: ")`** waits for player to type
2. **`.lower()`** converts to lowercase (P → p, A → a)
3. **`.strip()`** removes extra spaces before/after

**Example:**
```
Player types: "  P  "
After .lower(): "  p  "
After .strip(): "p"
Result: guess = "p"
```

---

## Part 8: Input Validation

### Check if exactly ONE letter:
```python
if len(guess) != 1:
    print("Please enter only ONE letter!\n")
    continue
```
- **`len(guess)`** counts characters typed
- **`!= 1`** means "not equal to 1"
- If they typed "abc" (3 letters), show error
- **`continue`** skips rest of loop, asks for new guess

### Check if it's a LETTER:
```python
if not guess.isalpha():
    print("Please enter a letter, not a number!\n")
    continue
```
- **`.isalpha()`** checks if it's a letter (a-z, A-Z)
- **`not`** reverses the check (if NOT a letter)
- If they typed "5" or "!", show error

### Check if already guessed:
```python
if guess in guessed_letters:
    print("You already guessed that letter!\n")
    continue
```
- **`in`** checks if letter exists in the list
- If already guessed, show error and ask again

---

## Part 9: Add Guess to List

```python
guessed_letters.append(guess)
```
- **`.append()`** adds item to end of list
- Adds the guess to track all guesses made

**Example:**
```
Before: guessed_letters = ['a', 'e']
After .append('p'): guessed_letters = ['a', 'e', 'p']
```

---

## Part 10: Check if Correct

```python
if guess in secret_word:
    correct_letters.append(guess)
    print(f"Good! '{guess}' is in the word!\n")
else:
    wrong_guesses += 1
    print(f"Wrong! '{guess}' is not in the word.\n")
```

**If CORRECT:**
- **`if guess in secret_word:`** checks if letter is in word
- **`.append()`** adds to correct_letters
- Print success message
- Letter will appear in display next time

**If WRONG:**
- **`else:`** runs if NOT in the word
- **`wrong_guesses += 1`** increases wrong count by 1 (same as `wrong_guesses = wrong_guesses + 1`)
- Print failure message

**Example:**
```
Secret word: "python"

Guess: 'p'
'p' in "python" → YES! Add to correct_letters ✅

Guess: 'a'
'a' in "python" → NO! Increase wrong_guesses ❌
```

Then loop repeats!

---

## Part 11: Game Over

```python
if wrong_guesses == max_wrong:
    print("GAME OVER!")
    print(f"The word was: {secret_word}")
    print("Try again next time!")
```

- After while loop ends (6 wrong guesses), this runs
- **`== max_wrong`** checks if lost the game
- Shows "GAME OVER!" message
- Reveals the secret word
- Encourages them to play again

---

## Program Flow Diagram

```
START
  ↓
Import random module
  ↓
Pick random word from list
  ↓
Initialize game variables (lists and counters)
  ↓
Display welcome message
  ↓
━━━━━━━━━━━━━━━━━━━
  GAME LOOP STARTS
━━━━━━━━━━━━━━━━━━━
  ├─ Display current word with blanks
  ├─ Check if player won?
  │   ├─ YES → Print "YOU WON!" + BREAK
  │   └─ NO → Continue
  ├─ Get player's guess
  ├─ Validate the input
  ├─ Check if guess is correct
  │   ├─ YES → Add to correct_letters + success message
  │   └─ NO → Increase wrong_guesses + failure message
  └─ (Loop continues until win or 6 wrong guesses)
━━━━━━━━━━━━━━━━━━━
  GAME LOOP ENDS
━━━━━━━━━━━━━━━━━━━
  ↓
Check if lost (6 wrong guesses)
  ├─ YES → Print "GAME OVER!" + reveal word
  └─ NO → Already won in loop
  ↓
END
```

---

## Key Python Concepts Used

| Concept | Purpose | Example |
|---------|---------|---------|
| **import** | Brings in a module | `import random` |
| **List** | Stores multiple items | `words = ['python', 'hangman']` |
| **random.choice()** | Picks random item | `random.choice(words)` |
| **len()** | Counts items | `len("python")` = 6 |
| **f-string** | Puts variables in text | `f"Word: {display}"` |
| **while loop** | Repeats until condition is false | `while wrong < 6:` |
| **for loop** | Goes through each item | `for letter in word:` |
| **if-else** | Makes decisions | `if x in list: ... else: ...` |
| **append()** | Adds to list | `list.append(item)` |
| **in operator** | Checks if exists | `if 'a' in word:` |
| **String methods** | Modify strings | `.lower()`, `.strip()`, `.isalpha()` |
| **break** | Exits loop | `break` |
| **continue** | Skips to next iteration | `continue` |

---

## What Each Variable Does

| Variable | Type | Purpose | Example |
|----------|------|---------|---------|
| `words` | List | All possible words | `['python', 'hangman', ...]` |
| `secret_word` | String | The word to guess | `'python'` |
| `word_length` | Number | How many letters | `6` |
| `guessed_letters` | List | All letters guessed | `['a', 'e', 'p']` |
| `correct_letters` | List | Correct guesses only | `['p', 'y', 't']` |
| `wrong_guesses` | Number | Wrong guess counter | `0, 1, 2, ...` |
| `max_wrong` | Number | Max wrong allowed | `6` |
| `display` | String | Shows word progress | `'p _ t _ o _'` |
| `guess` | String | Current guess | `'a'` |

---

## Summary

This Hangman Game uses fundamental Python concepts to create an interactive game:

✅ **random module** - Picks random words  
✅ **Lists** - Store guessed and correct letters  
✅ **Loops** - Keep game running, process each letter  
✅ **Conditionals** - Make decisions (correct/wrong)  
✅ **String methods** - Validate and process input  
✅ **Input/Output** - Get guesses and show progress  

The game logic is simple but effective:
1. Pick a random word
2. Loop until win or lose
3. Show progress
4. Validate input
5. Check if correct
6. Repeat until game ends

This foundation can be extended with difficulty levels, scoring systems, hints, and more!

---

**Happy learning and coding!** 🐍
