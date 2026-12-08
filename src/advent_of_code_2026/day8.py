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
import math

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


def find_step_that_wrote(index: int, seed_length: int) -> int:
    """Return which 1-based step N appended the letter at 0-based `index` (`index >= seed_length`).

    Step 1 appends 1 letter, Step 2 appends 2, ..., Step N appends N.
    So right BEFORE step N starts, steps 1..(N - 1) have appended:
        1 + 2 + ... + (N - 1) = (N - 1) * N // 2  letters after the seed.
    And right AFTER step N finishes, steps 1..N have appended:
        1 + 2 + ... + N       = N * (N + 1) // 2  letters after the seed.

    Let `offset = index - seed_length` be how many letters past the seed `index` sits.
    We want the unique step N where:
        (N - 1) * N / 2 <= offset < N * (N + 1) / 2
    Multiplying all three parts by 2:
        N^2 - N <= 2 * offset < N^2 + N
    =>  (N - 1)^2 <=  2 * offset < (N + 1)^2

    The square root `math.isqrt(2 * offset)` can ONLY be `N - 1` or `N`.
    """
    offset_after_seed = index - seed_length
    step = math.isqrt(2 * offset_after_seed) + 1

    if (step - 1) * step // 2 > offset_after_seed:
        step -= 1

    return step


def trace_letter_at(seed: str, index: int) -> str:
    """Find the letter at 0-based `index` by jumping backwards into `seed`.

    Picture the extended string for `seed = "abcde"` (length 5) as numbered blocks:

        Index:   0 1 2 3 4 | 5 | 6 7 | 8 9 10 | 11 12 13 14 | ...
        Letter:  a b c d e | a | c b | e d c  | c  a  e  d  | ...
        Block:   ---seed-- |S1 | S2  |  S3    |     S4      |

    Ask: "Which step wrote `index`, and which earlier index did it copy from?"
    Repeat on that earlier index until we land inside the seed (`index < len(seed)`).

    Concrete 2-jump walkthrough for `seed = "abcde"` (L = 5), `index = 44`:
      - Jump 1 (`index = 44`):
          * Step 9 owns indices 41..49 (since 5 + 8*9//2 = 41), so `44` is at offset
            `44 - 41 = 3` inside Step 9's block.
          * Step 9 copied 9 letters starting at 0-based index `9 - 1 = 8`, i.e. indices
            `[8..16]`, and pasted them in REVERSE into `[41..49]`.
          * Offset `0` (`41`) came from the last copied index `16`, so offset `3` (`44`)
            came from `16 - 3 = 13`. Jump to `index = 13`.
      - Jump 2 (`index = 13`):
          * Step 4 owns indices 11..14 (since 5 + 3*4//2 = 11), so `13` is at offset
            `13 - 11 = 2`.
          * Step 4 copied `[3, 4, 5, 6]` in reverse into `[11, 12, 13, 14]`:
            offset 0 (`11`) <- `6`, offset 1 (`12`) <- `5`, offset 2 (`13`) <- `4`.
          * Jump to `index = 4`.
      - Done: `4 < 5` (inside `"abcde"`), so return `seed[4] == 'e'`.
    """
    seed_length = len(seed)
    # Special case: with a 1-letter seed, every letter is seed[0].
    if seed_length == 1:
        return seed[0]

    while index >= seed_length:
        step = find_step_that_wrote(index, seed_length)

        # Where step N began writing its N reversed letters:
        block_start = seed_length + (step - 1) * step // 2
        offset_in_block = index - block_start

        # Step N copied the N letters at 0-based indices [step - 1 .. 2*step - 2] in reverse:
        #   offset 0 -> copied from the last source index (2*step - 2)
        #   offset k -> copied from (2*step - 2) - k
        last_copied_index = 2 * step - 2
        index = last_copied_index - offset_in_block

    return seed[index]


def build_password_fast(seed: str, password_start: int, password_len: int) -> str:
    """Compute the password without building the full string by tracing each letter backwards.

    Trace each of the `password_len` characters independently to avoid all slice-splitting logic.
    """
    start_index = password_start - 1
    return "".join(
        trace_letter_at(seed, start_index + offset)
        for offset in range(password_len)
    )


def part1(seed: str, password_start: int, password_len: int) -> str:
    return build_password(seed, password_start, password_len)


def part2(seed: str, password_start: int, password_len: int) -> str:
    password_start_mod = 100000000000000
    return build_password_fast(seed, password_start_mod + password_start, password_len)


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
