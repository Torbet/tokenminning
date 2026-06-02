from datetime import date, timedelta

from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Attempt, Question

START = date(2026, 6, 2)
DATA = [
    (
        "Spell TOKEN MINE with the NATO phonetic alphabet, then give each NATO word's length.",
        ["Tango Oscar Kilo Echo November Mike India November Echo 5 5 4 4 8 4 5 8 4"],
    ),
    (
        "Give the Roman numerals for 49, 58, 94 and 2026 in order.",
        ["XLIX LVIII XCIV MMXXVI"],
    ),
    (
        "Encode PROMPT MINE using ROT13, then reverse the encoded word order.",
        ["ZVAR CEBZCG"],
    ),
    (
        "Decode GBXRA ZVAR using ROT13, then spell the result with NATO words.",
        ["Tango Oscar Kilo Echo November Mike India November Echo"],
    ),
    (
        "Apply Atbash to TOKENMINE, then split the result after five letters.",
        ["GLPVM NRMV"],
    ),
    (
        "Shift CODEGOLF forward by three letters with a Caesar cipher.",
        ["FRGHJROI"],
    ),
    (
        "Give the first six prime numbers with their squares as ordered pairs.",
        ["2 4, 3 9, 5 25, 7 49, 11 121, 13 169", "2 4 3 9 5 25 7 49 11 121 13 169"],
    ),
    (
        "List the first eight Fibonacci numbers, starting with 1 and 1.",
        ["1, 1, 2, 3, 5, 8, 13, 21", "1 1 2 3 5 8 13 21"],
    ),
    (
        "Convert binary 101101, 111000 and 1000001 to decimal.",
        ["45 56 65", "45, 56, 65"],
    ),
    (
        "Convert decimal 14, 31, 127 and 255 to hexadecimal.",
        ["E 1F 7F FF", "0E 1F 7F FF"],
    ),
    (
        "Convert hexadecimal 2A, 40, 7B and FF to decimal.",
        ["42 64 123 255", "42, 64, 123, 255"],
    ),
    (
        "Give the ASCII decimal codes for A, z, 0 and space.",
        ["65 122 48 32", "65, 122, 48, 32"],
    ),
    (
        "Give the element symbols for atomic numbers 1, 6, 8, 11 and 26.",
        ["H C O Na Fe", "H, C, O, Na, Fe"],
    ),
    (
        "Give the atomic numbers for H, C, O, Na and Fe.",
        ["1 6 8 11 26", "1, 6, 8, 11, 26"],
    ),
    (
        "Name the SI prefixes for 10^-9, 10^-6, 10^-3, 10^3 and 10^6.",
        ["nano micro milli kilo mega", "nano, micro, milli, kilo, mega"],
    ),
    (
        "List the maximum electron capacities of the first four atomic shells.",
        ["2, 8, 18, 32", "2 8 18 32"],
    ),
    (
        "Spell MINING with the NATO phonetic alphabet, then reverse the word order.",
        ["Golf November India November India Mike"],
    ),
    (
        "Give the Roman numerals for the first five square numbers in descending order.",
        ["XXV XVI IX IV I", "XXV, XVI, IX, IV, I"],
    ),
    (
        "Convert the Roman numerals XLII, XCIX and CDIV to decimal.",
        ["42 99 404", "42, 99, 404"],
    ),
    (
        "List the first six powers of three, starting at one.",
        ["1, 3, 9, 27, 81, 243", "1 3 9 27 81 243"],
    ),
    (
        "Evaluate 7*8 + 9^2 - 10.",
        ["127"],
    ),
    (
        "Evaluate (12 + 18) * 4 - 7^2.",
        ["71"],
    ),
    (
        "Give the prime factorization of 756 using exponents.",
        ["2^2 3^3 7", "2^2 * 3^3 * 7", "2 2 3 3 3 7"],
    ),
    (
        "Give the greatest common divisor and least common multiple of 84 and 126.",
        ["42 252", "42, 252"],
    ),
    (
        "Sort these words alphabetically: token, mine, prompt, golf, model.",
        ["golf mine model prompt token", "golf, mine, model, prompt, token"],
    ),
    (
        "Sort these numbers ascending: 34, 5, 21, 8, 13, 3.",
        ["3 5 8 13 21 34", "3, 5, 8, 13, 21, 34"],
    ),
    (
        "Give the initials of the planets in reverse order from the Sun.",
        ["N U S J M E V M", "NUSJMEVM"],
    ),
    (
        "Give the first letters of the NATO words for A, B, C, X, Y and Z.",
        ["A B C X Y Z", "ABCXYZ"],
    ),
    (
        "Write the English words for 14, 19, 27 and 42 in alphabetical order.",
        [
            "forty two fourteen nineteen twenty seven",
            "forty-two fourteen nineteen twenty-seven",
        ],
    ),
    (
        "Give the Scrabble tile values for CODEGOLF, followed by their total.",
        ["3 1 2 1 2 1 1 4 15", "3, 1, 2, 1, 2, 1, 1, 4, 15"],
    ),
]


class Seeder:
    async def seed(self, session: AsyncSession) -> None:
        for i, (text, answers) in enumerate(DATA):
            day = START + timedelta(days=i)
            q = await session.scalar(select(Question).where(Question.day == day))
            if q:
                if q.text != text or q.answers != answers:
                    await session.execute(
                        delete(Attempt).where(Attempt.question_id == q.id)
                    )
                    q.text = text
                    q.answers = answers
            else:
                session.add(Question(day=day, text=text, answers=answers))
        await session.commit()
