"""spot_quiz.py - which of these names would you question?"""
NAMES = {"requests": False, "reqeusts": True, "lodash": False, "lodash-utils-pro": True}

def score(answers, key=NAMES):
    return sum(answers.get(n) == v for n, v in key.items()), len(key)

if __name__ == "__main__":
    print(score({"requests": False, "reqeusts": True, "lodash": False}))
