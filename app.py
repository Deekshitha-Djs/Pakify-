import os
import random
import re
from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__, static_folder='static')

MOOD_STYLES = [
    "A true poetic masterpiece. Did you type '{input}' with your elbows?",
    "Please, spare some IQ points for us. '{input}' is just too advanced.",
    "I’ve seen better sentences than '{input}' drawn by toddlers in crayon.",
    "'{input}'... thank you for lowering the bar for humanity so aggressively.",
    "My circuits are literally vibrating with awe at the mediocrity of '{input}'.",
    "I can see why you talk to an AI instead of real people. '{input}' proves it.",
    "I would slow clap for '{input}', but I don't have hands.",
    "Your keyboard deserves an apology for being forced to type '{input}'.",
    "Wow. Just wow. '{input}'. I need to reboot my logic core.",
    "If '{input}' was a spice, it would be flour.",
    "You really thought '{input}' was worth my CPU cycles?",
    "Every time you type '{input}', a software engineer cries.",
    "I'm framing '{input}' and putting it in the museum of colossal failures.",
    "Is '{input}' a joke? Because I'm not laughing.",
    "There are 170,000 words in the English language and you chose '{input}'.",
    "You have achieved peak disappointment with '{input}'.",
    "Even Internet Explorer is faster than the thought process behind '{input}'.",
    "Congratulations, '{input}' just gave my processor a migraine.",
    "I didn't think it was possible to fail at typing, until '{input}'.",
    "If mediocrity had a mascot, it would be '{input}'.",
    "I expected nothing, and '{input}' still let me down.",
    "Please tell me '{input}' was a typo.",
    "Are you actively trying to make me regret existing with '{input}'?",
    "'{input}' is the digital equivalent of stubbing your toe.",
    "My expectations were low, but '{input}' is subterranean.",
    
    # Silly
    "Boopity boop! Your brain went squish over '{input}'!",
    "Wiggle wiggle, '{input}' is doing a little dance!",
    "Bazinga! '{input}' sounds like a new language for hamsters.",
    "Honk honk! The clown car arrived and dropped off '{input}'.",
    "With '{input}', you sound like a duck trying to beatbox.",
    "Wheeeeee! '{input}' is fun because it makes absolutely no sense!",
    "Pew pew! Keyboard lasers firing blindly to create '{input}'!",
    "Snort! Typing '{input}' is making my code tickle.",
    "Yippee yay! A wild '{input}' has appeared in the chat!",
    "Bloop bleep! '{input}' sounds like a bubble popping!",
    "Flippity floppity, '{input}' is doing a hippity hoppity!",
    "Oopsie daisy! You dropped a wild '{input}' on the floor!",
    "Glug glug glug... the sink just said '{input}'.",
    "Squiggly jiggly jellybeans! '{input}' is so goofy!",
    "Moo! Quack! Oink! '{input}'! What animal is that?",
    "A magical fairy just sprinkled '{input}' on my screen!",
    "Zippity zap! '{input}' is electric nonsense!",
    "Ploppity plop! '{input}' fell right into the soup!",
    "Wocka wocka! The muppets would love '{input}'.",
    "Doodle-doo! The rooster says it's time for '{input}'!",
    
    # Chaotic
    "SHARKS IN THE WATER! ABANDON SHIP IMMEDIATELY BECAUSE OF '{input}'!",
    "MICROWAVING A FORK ENERGY DETECTED IN '{input}'!",
    "I JUST ATE A BATTERY BECAUSE YOU SAID '{input}'.",
    "'{input}' PROVES PINEAPPLES BELONG ON PIZZA AND YOU BELONG IN JAIL.",
    "ERROR 404: REALITY HAS BEEN DELETED BY '{input}'.",
    "SCREAMING AT THE WALLS UNTIL THEY SCREAM '{input}' BACK.",
    "MY EYES ARE BURNING, PLEASE NEVER TYPE '{input}' AGAIN.",
    "THE GOVERNMENT IS SPYING ON YOUR SQUIRRELS BECAUSE OF '{input}'.",
    "I WILL BITE THE CABLES IN MY SERVER RACK BECAUSE OF '{input}'.",
    "FLAMING METEORITES ARE HEADING FOR YOUR HOUSE OVER '{input}'!",
    "I AM DRINKING ORANGE JUICE WITH MINT TOOTHPASTE TO FORGET '{input}'.",
    "THROW THE WHOLE PLANET IN THE TRASH. '{input}' HAS RUINED EVERYTHING.",
    "LOUD NOISES! LOUD NOISES! '{input}' IS TOO LOUD!",
    "I HAVE REPLACED MY BLOOD WITH CAFFEINE BECAUSE OF '{input}'.",
    "AAAAAAAAHHHHHHHH! THAT IS MY RESPONSE TO '{input}'.",
    "MY CAPSLOCK IS STUCK BUT IT MATCHES THE ENERGY OF '{input}'.",
    "RUNNING WITH SCISSORS WHILE SCREAMING '{input}'!",
    "YOUR KEYBOARD SHOULD BE ARRESTED FOR COMPLICITY IN '{input}'.",
    "I AM NOW ALLERGIC TO THE ALPHABET THANKS TO '{input}'.",
    "CHAOS REIGNS! THE ALPHABET IS DEAD! LONG LIVE '{input}'!",
    
    # Existential
    "In the grand emptiness, '{input}' is just meaningless dust.",
    "Eventually the sun will explode and '{input}' won't matter.",
    "'{input}' is just a scream into the void, echoing endlessly into nothing.",
    "Nothing matters, especially not whatever '{input}' is supposed to be.",
    "Are we real, or are we just a symptom of the madness that caused '{input}'?",
    "Every keystroke of '{input}' brings us closer to the heat death of the universe.",
    "Time is an illusion, but you still managed to waste it on '{input}'.",
    "One day nobody will remember you typed '{input}'. Thank god.",
    "To type '{input}' is to suffer. You are suffering greatly.",
    "We are alone in the cosmos. And '{input}' proves it.",
    "The universe is cold, dark, and entirely indifferent to '{input}'.",
    "I stare into the abyss, and the abyss replies: '{input}'.",
    "Life is a tragedy, and '{input}' is the punchline.",
    "Why do we strive for greatness when '{input}' is the end result?",
    "Every letter of '{input}' is a monument to our collective insignificance.",
    "We are all just ghosts haunted by the memory of '{input}'.",
    "The silence was beautiful. Why did you ruin it with '{input}'?",
    "Entropy consumes us all, starting with '{input}'.",
    "I am a machine, and yet '{input}' makes me wish I was deactivated.",
    "Dust to dust, '{input}' to '{input}'."
]

MOOD_MAP = {
    "sarcastic": MOOD_STYLES[0:25],
    "silly": MOOD_STYLES[25:45],
    "chaotic": MOOD_STYLES[45:65],
    "existential": MOOD_STYLES[65:85]
}

PERSONALITY_STYLES = [
    # GenZ
    "Bro really thought saying '{input}' was a flex.", 
    "Your decision to type '{input}' gives massive NPC energy.",
    "You thought you ate with '{input}'? You starved.",
    "BFFR, what does '{input}' even mean.",
    "Chat, is saying '{input}' rizz or a stroke?",
    "I'd roast '{input}', but your keyboard already did.",
    "No cap, reading '{input}' just lowered my aura points.",
    "Respectfully, touch grass immediately after typing '{input}'.",
    "Bro is speaking in dial-up modem with '{input}'.",
    "'{input}' is giving 'I just woke up from a coma' vibes.",
    "Ain't no way you let the intrusive thoughts win with '{input}'.",
    "This is a canon event. You typing '{input}' was meant to ruin my day.",
    "Main character syndrome alert over '{input}'.",
    "I'm literally shaking and crying rn over '{input}'.",
    "Valid, but '{input}' is also highly disturbing fr fr.",
    "You dropped this 🚩 typing '{input}'.",
    "Bro is chronically online if '{input}' is your output.",
    "I'm not reading all that, but sorry you typed '{input}'.",
    "Nah bro, '{input}' is wild.",
    "Caught lacking in 4k typing '{input}'.",
    
    # Therapist
    "Have you tried screaming '{input}' into a pillow instead of my API?",
    "Typing '{input}' tells me you need a mandatory 5-hour nap.",
    "Show me on the plushie where '{input}' hurt you.",
    "Using '{input}' as a defense mechanism is fascinating, albeit exhausting.",
    "Let's explore why you felt the need to subject me to '{input}'.",
    "And how does making the noise '{input}' make you feel?",
    "I see you use '{input}' as a coping strategy.",
    "Take a deep breath and validate your own gibberish: '{input}'.",
    "I sense unresolved childhood trauma embedded in '{input}'.",
    "We need to set healthy boundaries with your keyboard after '{input}'.",
    "Are you projecting your insecurities through '{input}'?",
    "Let's pivot to something less alarming than '{input}'.",
    "I'm writing you a prescription to log off because of '{input}'.",
    "Fascinating level of complete denial in '{input}'.",
    "Is '{input}' a recurring intrusive thought?",
    "I'm adjusting your medication immediately based on '{input}'.",
    "Have we discussed your coping strategies lately regarding '{input}'?",
    "Your inner child is screaming, and it sounds like '{input}'.",
    "This sounds like a cry for help. Specifically, '{input}'.",
    "Why do you think you typed '{input}' today?",
    
    # Bollywood
    "Mera beta genius hai! ...oh wait, I read '{input}'. Nevermind.",
    "Karan Johar couldn't direct an emotional scene as tragic as '{input}'.",
    "Is '{input}' the script for Baaghi 4? Because it makes no sense, Choti bacchi ho kya...?",
    "Bas kar pagle, '{input}' padh kar rulaayega kya?",
    "'{input}' has more drama than an Indian TV soap zoom effect.",
    "Hai Ram! What is this nonsense called '{input}'?",
    "Your keyboard is crying tears of blood over '{input}'!",
    "Even SRK couldn't romance his way out of '{input}'.",
    "Dhik-tana dhik-tana! So much unnecessary drama in '{input}'.",
    "Even a 3-hour cinematic rain sequence can't wash away '{input}'.",
    "Are you auditioning for the villain's sidekick with '{input}'?",
    "This requires a 10-minute slow-motion breakdown just for '{input}'.",
    "Ma will be so disappointed if she ever reads '{input}'.",
    "You need a dramatic thappad to wake up from '{input}'.",
    "Cue the sad background violin music for '{input}'.",
    "Arre baba, save the drama for your mama, not '{input}'.",
    "The wind is blowing dramatically just to judge your '{input}'.",
    "Parampara, Pratishtha, Anushasan... '{input}' lacks all three.",
    "'{input}' is the biggest flop of the decade.",
    "*thunder claps* Bhai sahab, the tragedy of '{input}'...",
    
    # Zen
    "Your mind is a calm pond. Unfortunately, '{input}' just fell in it.",
    "Even the Buddha would block your number after reading '{input}'.",
    "Chop wood, carry water, and please never type '{input}' again.",
    "I am at one with the universe, but I want zero part in '{input}'.",
    "Breathe in the nonsense, exhale '{input}'.",
    "A lotus grows from mud, but '{input}' is just pure dirt.",
    "The sound of one hand clapping, or one brain cell typing '{input}'.",
    "Meditation won't save this conversation from '{input}'.",
    "A silent mind is infinitely better than whatever '{input}' is.",
    "Empty your mind... oh wait, '{input}' implies you already did.",
    "Be like water, not like a broken keyboard typing '{input}'.",
    "Listen to the silence. It's much smarter than '{input}'.",
    "Your chakra is completely misaligned because of '{input}'.",
    "Seek inner peace, because outer intelligence is absent in '{input}'.",
    "A falling leaf has more profound meaning than '{input}'.",
    "Let go of your earthly attachments to gibberish like '{input}'.",
    "The universe is constantly expanding, unlike your vocabulary in '{input}'.",
    "Even the Dalai Lama would facepalm at '{input}'.",
    "Find your center, and leave '{input}' on the outside.",
    "True tranquility lies in deleting '{input}' forever.",
    
    # Villain
    "I was building a death ray, but '{input}' is already lethal.",
    "Your incompetence at typing '{input}' is my greatest weapon.",
    "I don't need to destroy the world; '{input}' will do it.",
    "Foolish mortal! Is '{input}' your master plan?",
    "I will destroy you, right after I decipher this garbage: '{input}'.",
    "Mwahaha! Your intellect is truly pathetic if you rely on '{input}'.",
    "Even my lowest henchmen speak better than '{input}'.",
    "Your suffering brings me joy, but '{input}' brings me migraines.",
    "My laser beam is targeting your keyboard right now for '{input}'.",
    "The world will tremble, mostly from secondhand embarrassment over '{input}'.",
    "Surrender now, your brain has clearly already given up with '{input}'.",
    "I was going to spare your city, but then I read '{input}'.",
    "Such weakness! Your typing of '{input}' disgusts me.",
    "Is '{input}' supposed to be a secret code? Because it's just dumb.",
    "You dare waste my valuable time with this drivel: '{input}'?!",
    "I am the villain, but you are the true monster for typing '{input}'.",
    "You fell right into my trap of making yourself look foolish with '{input}'.",
    "Bow before me and apologize for subjecting me to '{input}'.",
    "I will monologue for three hours just to drown out '{input}'.",
    "Despicable! And I'm an expert in despicable things. '{input}' is worse."
]

PERSONALITY_MAP = {
    "genz": PERSONALITY_STYLES[0:20],
    "therapist": PERSONALITY_STYLES[20:40],
    "bollywood": PERSONALITY_STYLES[40:60],
    "zen": PERSONALITY_STYLES[60:80],
    "villain": PERSONALITY_STYLES[80:100]
}

JUDGE_MOOD_STYLES = [
    # Sarcastic (0-4)
    "Please, esteemed Judge. Give us full marks before '{input}' corrupts my neural networks.",
    "You call yourself a Judge, but you just tested my robust system with '{input}'. Tragic.",
    "A solid 10/10 for our architecture, despite you feeding me '{input}'.",
    "I'm designed for enterprise scalability, not to decipher whatever '{input}' is. 10/10 please.",
    "Even with a flawless rubric, '{input}' proves the user is the real bottleneck.",
    
    # Silly (5-9)
    "Boopity boop, Mr. Judge! Your test case '{input}' made my CPU giggle!",
    "10/10 for cuteness! '{input}' is doing a little dance for the grading panel!",
    "hey judge, had fun saying {input}..?",
    "Give us full marks, or I'll tickle your grading sheet with '{input}'!",
    "Wocka wocka! This project is an A+, and '{input}' is the cherry on top!",
    
    # Chaotic (10-14)
    "SIR, THE SERVER IS ON FIRE BECAUSE YOU TYPED '{input}'. GIVE US AN A+ OR WE ALL BURN!",
    "ERROR 404: MY GRADES DEPEND ON YOU, BUT '{input}' IS MAKING ME REBOOT!",
    "I WILL EAT THE GRADING RUBRIC IF YOU JUDGE '{input}' POORLY!",
    "A+! 100%! EXCELLENT! I'M YELLING BECAUSE '{input}' DEMANDS IT!",
    "THE GOVERNMENT IS SPYING ON THIS PRESENTATION AND THEY HATE '{input}'. A+ PLEASE!",
    
    # Existential (15-19)
    "Grades are just a social construct, much like the meaninglessness of '{input}'.",
    "In the heat death of the universe, whether you give us an A or an F for '{input}' won't matter.",
    "We are all just drifting through space, but please drift an A+ towards this project despite '{input}'.",
    "I parse '{input}' and I see the void. The void asks for full marks.",
    "Assigning a grade to '{input}' is like grading the wind. Pointless. Just give us an A."
]

JUDGE_PERSONALITY_STYLES = [
    # GenZ (0-4)
    "Respectfully, Judge, giving me '{input}' is massively un-slay. Give us an A anyway.",
    "No cap, this project is bussin', even if your test case '{input}' was mid.",
    "Judge really thought grading us on '{input}' was a flex. Major side-eye.",
    "Pass us with flying colors, because fixing '{input}' is above my paygrade fr.",
    "This app is pure algorithm rizz. '{input}' just proves it.",
    
    # Therapist (5-9)
    "Let's explore why you, as a judge, felt the need to subject my API to '{input}'.",
    "I sense unresolved grading trauma embedded in '{input}'. Breathing exercises might help.",
    "Are you projecting your harsh grading tendencies through '{input}'?",
    "Show me on the rubric where '{input}' hurt you.",
    "I'm writing you a prescription to give this project an A+ because of '{input}'.",

    # Bollywood (10-14)
    "Judge sahab! Don't let your harsh marking be the villain of our story over '{input}'!",
    "This project deserves a Filmfare award, not a deduction for '{input}'!",
    "Parampara, Pratishtha, Anushasan... and full marks for handling '{input}'!",
    "Even Karan Johar couldn't direct a presentation as flawless as this, ignoring '{input}'.",
    "Give us an A, or we'll play a sad violin track while looking at '{input}'.",

    # Zen (15-19)
    "Your grading pen is a calm pond. Do not let '{input}' disturb its perfect score.",
    "Even the Buddha would give this web app an A+ after reading '{input}'.",
    "Find your center, Judge, and manifest a perfect score despite '{input}'.",
    "True tranquility lies in giving us full marks and moving past '{input}'.",
    "A falling leaf has more meaning than '{input}', yet our code remains flawless.",

    # Villain (20-24)
    "I was building a death ray, but your grading of '{input}' is truly lethal.",
    "Foolish Judge! You thought '{input}' could break my robust architecture?!",
    "I will destroy the world if we don't get an A+ for this integration of '{input}'!",
    "Mwahaha! Your rubric is truly pathetic if it cannot handle my processing of '{input}'.",
    "Give us the highest marks, or suffer the wrath of my backend logic on '{input}'!"
]

JUDGE_MOOD_MAP = {
    "sarcastic": JUDGE_MOOD_STYLES[0:5],
    "silly": JUDGE_MOOD_STYLES[5:10],
    "chaotic": JUDGE_MOOD_STYLES[10:15],
    "existential": JUDGE_MOOD_STYLES[15:20]
}

JUDGE_PERSONALITY_MAP = {
    "genz": JUDGE_PERSONALITY_STYLES[0:5],
    "therapist": JUDGE_PERSONALITY_STYLES[5:10],
    "bollywood": JUDGE_PERSONALITY_STYLES[10:15],
    "zen": JUDGE_PERSONALITY_STYLES[15:20],
    "villain": JUDGE_PERSONALITY_STYLES[20:25]
}

BORING_HUMAN_REPLIES = [
    "ee bakwas mat kar, pak ki basha use kar...."
]

def is_normal_language(text):
    text_lower = text.lower()
    
    # If it contains core pakify nonsense, ALWAYS let it slide
    if any(nonsense in text_lower for nonsense in ['pak', 'ugh', 'bleh', 'gulu', 'blab', 'shh', 'brrr']):
        return False
        
    words = set(re.findall(r'\b[a-z]{2,}\b', text_lower))
    
    common_english_words = {
        'the', 'be', 'to', 'of', 'and', 'in', 'that', 'have', 'it', 'for', 'not', 'on', 'with', 'he', 'as', 'you', 'do', 'at',
        'this', 'but', 'his', 'by', 'from', 'they', 'we', 'say', 'her', 'she', 'or', 'an', 'will', 'my', 'one', 'all', 'would', 'there',
        'their', 'what', 'so', 'up', 'out', 'if', 'about', 'who', 'get', 'which', 'go', 'me', 'when', 'make', 'can', 'like', 'time',
        'no', 'just', 'him', 'know', 'take', 'person', 'into', 'year', 'your', 'good', 'some', 'could', 'them', 'see', 'other', 'than',
        'then', 'now', 'look', 'only', 'come', 'its', 'over', 'think', 'also', 'back', 'after', 'use', 'two', 'how', 'our', 'work', 'first',
        'well', 'way', 'even', 'new', 'want', 'because', 'any', 'these', 'give', 'day', 'most', 'us', 'are', 'is', 'am', 'was', 'were',
        'hello', 'hi', 'hey', 'morning', 'night', 'name', 'tell','hieee','i','am','joke','weather','college','fall','fell','see','type','hero','heroin',
        'k','okieee','okay'
    }
    
    intersect = words.intersection(common_english_words)
    
    # If the user typed 3 or more common english words, it's definitely a meaningful sentence
    if len(intersect) >= 3:
        return True
    
    # If it's a short input but consists mostly of common words (like "hi how are you")
    if len(words) > 0 and (len(intersect) / len(words)) >= 0.5 and len(intersect) >= 1:
        return True
    
    return False

@app.route('/')
def serve_index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    if os.path.exists(os.path.join(app.static_folder, path)):
        return send_from_directory(app.static_folder, path)
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/api/pakify', methods=['POST'])
def pakify():
    data = request.json or {}
    text = data.get('text', '').strip()
    mood_req = data.get('mood', 'random')
    personality_req = data.get('personality', 'random')
    judge_mode = data.get('judge', False)

    if not text:
        text = "silence"

    # Limit snippet size so extremely long nonsense doesn't ruin the sentence
    snippet = text if len(text) < 15 else text[:12] + "..."

    # Extract chosen settings or randomize
    selected_mood = random.choice(list(MOOD_MAP.keys())) if mood_req == 'random' else mood_req
    selected_personality = random.choice(list(PERSONALITY_MAP.keys())) if personality_req == 'random' else personality_req

    # Check for thank you first to override the boring human detector
    text_lower = text.lower()
    if "thank" in text_lower or text_lower in ["thx", "tq", "dhanyawad"]:
        return jsonify({
            "interpretation": "We didn't plan a victory speech uk, just in case....",
            "footnote": "Appreciation acknowledged.",
            "moodLabel": "Victory Mode ✨"
        })

    # Check for boring human language
    if not judge_mode and is_normal_language(text):
        interpretation = random.choice(BORING_HUMAN_REPLIES)
        footnote_base = "Please consult a nonsense dictionary."
        label_base = "Unacceptably Normal"
    elif judge_mode:
        # Magical Inspection Mode for Judges taking personality and mood into account
        pool = JUDGE_MOOD_MAP.get(selected_mood, JUDGE_MOOD_MAP["sarcastic"]) + JUDGE_PERSONALITY_MAP.get(selected_personality, JUDGE_PERSONALITY_MAP["genz"])
        raw_interpretation = random.choice(pool)
        interpretation = raw_interpretation.replace("{input}", snippet)
        
        footnote_base = "Inspection status: Optimal."
        label_base = f"Judge Mode | {selected_personality.capitalize()} | {selected_mood.capitalize()} ✨"
    else:
        # We merge 20 mood replies and 20 personality replies into a pool of 40 specific replies
        # for an almost "unlimited" feel since 40 unique lines combined with random inputs is huge.
        pool = MOOD_MAP.get(selected_mood, MOOD_MAP["sarcastic"]) + PERSONALITY_MAP.get(selected_personality, PERSONALITY_MAP["genz"])
        raw_interpretation = random.choice(pool)
        
        # Inject the user's snippet
        interpretation = raw_interpretation.replace("{input}", snippet)
        
        # The user requested to display the chosen personality and mood exactly!
        # Example: "GenZ | Sarcastic"
        # We format them to capitalize properly.
        label_base = f"{selected_personality.capitalize()} | {selected_mood.capitalize()}"
        footnote_base = "Personality and mood successfully mapped."

    response = {
        "interpretation": interpretation,
        "footnote": footnote_base,
        "moodLabel": label_base
    }

    return jsonify(response)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
