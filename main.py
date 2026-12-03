import json, os, re

inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name_in = [f for f in os.listdir(inp) if f.endswith(".in")][0]
case = json.load(open(os.path.join(inp, name_in)))
name = case["name"]
mood = case["mood"]
history = case["history"]
message = case["message"]

MOOD = {
    "happy": "yay",
    "sad": "hug",
    "tired": "nap",
    "anxious": "safe",
    "angry": "vent",
    "excited": "hype",
    "lonely": "alone",
    "bored": "game",
}


def words(s):
    return re.findall(r"\w+", s)


def is_name(w):
    return w != "I" and w[0].isupper()


msg_words = {w.lower() for w in words(message) if len(w) >= 3}
recall = []
for line in history:
    if line.startswith("user: "):
        text = line[6:]
        if any(len(w) >= 3 and w.lower() in msg_words for w in words(text)):
            recall.extend(w for w in words(text) if is_name(w))
remember = [w for w in words(message) if is_name(w)]
tail = "m" + str(len(message))
reply = " ".join([name, MOOD[mood]] + recall + [tail])
answer = {"reply": reply, "remember": remember}
with open(os.path.join(out, name_in[:-3] + ".out"), "w", encoding="utf-8") as fh:
    fh.write(json.dumps(answer) + "\n")
