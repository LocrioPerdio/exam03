import random

level_one = ["bracket_validator", "cryptic_sorter"]
level_two = ["echo_validator", "mirror_matrix"]
level_three = ["hidenp", "inter", "number_base_converter", "pattern_tracker"]
level_four = ["anagram", "shadow_merge", "string_permutation_checker"]
level_five = ["string_sculptor", "twist_sequence"]
level_six = ["whisper_cipher"]

def next_exercise(level: list[str]):
    ex = random.sample(level, 1)
    return ex

print(next_exercise(level_three))