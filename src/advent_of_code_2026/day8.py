"""
--- Day 8: Word Pass ---

This mountain pass is the only entrance to a large underground neutrino collector, and so the Elves made sure to put a dedicated train station here for easy neutrino transportation.

To access the facility, you need to know a special word which acts as the password for the pass. The pass password word used to be too easy to guess, so now the Elves instead generate it anticryptographically from a seed and some parameters (your puzzle input). Once generated, you can pass the pass password word challenge by passing the pass password word to the pass facility warden.

The seed is a small string of letters that act as the starting point for the string extension algorithm. The algorithm lets you generate a much longer string of letters from the seed. The parameters tell you which letters in the much longer string are the actual password.

The algorithm extends the seed into a much longer string over a series of steps. Each step takes the string from the previous step as input and produces a new, longer string. (On step 1, there is no previous step, and so its input is the seed.)

On each step N (starting with N=1), find the N letters that start from the Nth letter in the string, and copy those letters in the reverse order to the end of the string. So, step 1 would use just the first letter of the string, step 2 would use the 2 letters starting with the 2nd letter in the string, step 3 would use the 3 letters starting with the 3rd letter in the string, and so on.

For example, suppose you had the following situation:

Seed: abcde
Password start: 60
Password length: 8
First, use the algorithm to extend the seed until it is long enough to contain the password. In this diagram, ^ points at the letters that are about to be copied, and v points at where those letters ended up (in reverse order) after that step completed:

Step 1:
abcde
^    v
abcdea

Step 2:
abcdea
 ^^   vv
abcdeacb

Step 3:
abcdeacb
  ^^^   vvv
abcdeacbedc

Step 4:
abcdeacbedc
   ^^^^    vvvv
abcdeacbedccaed

Step 5:
abcdeacbedccaed
    ^^^^^      vvvvv
abcdeacbedccaedebcae

Step 6:
abcdeacbedccaedebcae
     ^^^^^^         vvvvvv
abcdeacbedccaedebcaecdebca

Step 7:
abcdeacbedccaedebcaecdebca
      ^^^^^^^             vvvvvvv
abcdeacbedccaedebcaecdebcaaccdebc

Step 8:
abcdeacbedccaedebcaecdebcaaccdebc
       ^^^^^^^^                  vvvvvvvv
abcdeacbedccaedebcaecdebcaaccdebcdeaccdeb

Step 9:
abcdeacbedccaedebcaecdebcaaccdebcdeaccdeb
        ^^^^^^^^^                        vvvvvvvvv
abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccde

Step 10:
abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccde
         ^^^^^^^^^^                               vvvvvvvvvv
abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd

Step 11:
abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd
          ^^^^^^^^^^^                                       vvvvvvvvvvv
abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc
Once the string is long enough to contain the password, it can be read from the string based on the "Password start" and "Password length" parameters:

Password starting at 60th letter, 8 letters long:
abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc
                                                           ^^^^^^^^
So, in this example, the password is dceacbed.

Using the seed, password start, and password length given to you by the Elves, what is the password?

--- Part Two ---

The pass facility warden says the pass password word does not pass. The Elves look worried for a moment, but then realize they forgot to tell you about a recent change to the security protocol:

You need to add 100000000000000 to the "Password start" value.

So, using the same example as before:

Seed: abcde
Password start: 60
Password length: 8
The actual password start value you would need to use in this example is 100000000000060. After running the string extension algorithm a bit longer, you can find the correct password in the extended string by looking at the 8 letters starting with the 100000000000060th letter: edebcaac.

Add 100000000000000 to your password start. What is the new password?
"""
from advent_of_code_2026.utils import read_day_file


def build_password(seed: str, password_start: int, password_len: int) -> str:
    password_generator = [c for c in seed]
    step = 1
    while len(password_generator) < (password_start + password_len):
        step_idx = step - 1
        to_copy = password_generator[step_idx:step_idx + step]
        reversed_to_copy = reversed(to_copy)
        password_generator.extend(reversed_to_copy)
        step += 1
    password_start_idx = password_start - 1
    password_subarray = password_generator[password_start_idx:password_start_idx + password_len]
    return "".join(password_subarray)


def part1(seed: str, password_start: int, password_len: int) -> str:
    return build_password(seed, password_start, password_len)


def part2(seed: str, password_start: int, password_len: int) -> str:
    password_start_mod = 100000000000000
    return build_password(seed, password_start_mod + password_start, password_len)


def parse_input(input_str: str) -> tuple[str, int, int]:
    lines = input_str.split("\n")
    seed = lines[0].split(": ")[1]
    password_start = lines[1].split(": ")[1]
    password_len = lines[2].split(": ")[1]
    return seed, int(password_start), int(password_len)


def main():
    input_str = read_day_file(8)
    seed, password_start, password_len = parse_input(input_str)
    result_part1 = part1(seed, password_start, password_len)
    print(result_part1)
    result_part2 = part2(seed, password_start, password_len)
    print(result_part2)


if __name__ == "__main__":
    main()
