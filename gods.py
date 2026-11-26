import random

# Each question: (question, correct answer, wrong1, wrong2, wrong3)
# Each god: (name, [5 questions])
GODS = [
    ("Zeus", [
        ("Who was the father of Zeus?", "Cronus", "Uranus", "Poseidon", "Hades"),
        ("What was the weapon of Zeus?", "The thunderbolt", "The trident", "The spear", "The bow"),
        ("Which mountain was the home of the gods?", "Mount Olympus", "Mount Pelion", "Mount Parnitha", "Mount Parnassus"),
        ("Who was the wife of Zeus?", "Hera", "Athena", "Demeter", "Artemis"),
        ("Which bird is linked to Zeus?", "The eagle", "The owl", "The dove", "The raven"),
    ]),
    ("Hera", [
        ("Hera was the goddess of what?", "Marriage", "Hunting", "Wisdom", "The harvest"),
        ("Which bird was sacred to Hera?", "The peacock", "The eagle", "The crow", "The swan"),
        ("What was Hera's relation to Zeus?", "Sister and wife", "Only his daughter", "Only his cousin", "No relation"),
        ("Who was the son of Hera and Zeus, the god of war?", "Ares", "Apollo", "Hermes", "Dionysus"),
        ("What was the Roman name of Hera?", "Juno", "Venus", "Minerva", "Diana"),
    ]),
    ("Poseidon", [
        ("Poseidon was the god of what?", "The sea", "The sky", "The underworld", "Fire"),
        ("What was his symbol?", "The trident", "The thunderbolt", "The lyre", "The caduceus"),
        ("Which city did he compete for with Athena?", "Athens", "Sparta", "Thebes", "Corinth"),
        ("Which animal is linked to Poseidon?", "The horse", "The lion", "The wolf", "The bear"),
        ("Which brother of Poseidon ruled the underworld?", "Hades", "Hephaestus", "Ares", "Hermes"),
    ]),
    ("Demeter", [
        ("Demeter was the goddess of what?", "Agriculture", "Love", "The moon", "War"),
        ("What was the name of her daughter?", "Persephone", "Ariadne", "Iphigenia", "Helen"),
        ("Who kidnapped her daughter?", "Hades", "Ares", "Hermes", "Apollo"),
        ("Which mysteries are linked to Demeter?", "The Eleusinian Mysteries", "The Olympic Games", "The Pythian Games", "The Panathenaea"),
        ("Which plant is a symbol of Demeter?", "Wheat", "The olive", "The cypress", "Ivy"),
    ]),
    ("Athena", [
        ("How was Athena born?", "From the head of Zeus", "From the sea", "From the Earth", "From Cronus"),
        ("Athena was the goddess of what?", "Wisdom", "Hunting", "Marriage", "Fire"),
        ("Which bird is a symbol of Athena?", "The owl", "The eagle", "The peacock", "The dove"),
        ("Which temple of hers stands on the Acropolis?", "The Parthenon", "The Temple of Olympian Zeus", "The Temple of Poseidon", "The Theseion"),
        ("Which tree did she give to the Athenians?", "The olive tree", "The oak", "The fig tree", "The orange tree"),
    ]),
    ("Apollo", [
        ("Apollo was the god of what?", "Light and music", "The sea", "War", "Fire"),
        ("Who was his twin sister?", "Artemis", "Athena", "Hera", "Hestia"),
        ("Which oracle belonged to him?", "The oracle of Delphi", "The oracle of Dodona", "The oracle of Olympia", "The oracle of Nemea"),
        ("Which instrument did he play?", "The lyre", "The flute", "The trumpet", "The drum"),
        ("Which plant was sacred to Apollo?", "The laurel", "The olive", "The vine", "The cypress"),
    ]),
    ("Artemis", [
        ("Artemis was the goddess of what?", "Hunting", "Marriage", "Wisdom", "Agriculture"),
        ("Which weapon did she use?", "The bow", "The sword", "The sling", "The spear"),
        ("Which heavenly body is linked to her?", "The moon", "The sun", "Mars", "Orion"),
        ("Who was her mother?", "Leto", "Hera", "Maia", "Rhea"),
        ("Which animal was sacred to her?", "The deer", "The horse", "The pig", "The bull"),
    ]),
    ("Ares", [
        ("Ares was the god of what?", "War", "Wine", "The sea", "Trade"),
        ("Who were his parents?", "Zeus and Hera", "Cronus and Rhea", "Hades and Persephone", "Poseidon and Amphitrite"),
        ("Which goddess did he love?", "Aphrodite", "Athena", "Artemis", "Hestia"),
        ("What was the Roman name of Ares?", "Mars", "Jupiter", "Apollo", "Mercury"),
        ("Who were his sons, personifications of fear?", "Deimos and Phobos", "Hypnos and Thanatos", "Helios and Selene", "Boreas and Zephyrus"),
    ]),
    ("Aphrodite", [
        ("Aphrodite was the goddess of what?", "Beauty and love", "Wisdom", "Hunting", "Agriculture"),
        ("Where was she born, according to Hesiod?", "From the sea foam", "From the head of Zeus", "From the Earth", "From a cloud"),
        ("Who was her son?", "Eros", "Hermes", "Hephaestus", "Dionysus"),
        ("Who was her husband?", "Hephaestus", "Ares", "Apollo", "Poseidon"),
        ("Which bird is linked to her?", "The dove", "The eagle", "The owl", "The hawk"),
    ]),
    ("Hephaestus", [
        ("Hephaestus was the god of what?", "Fire and the forge", "The sea", "Wine", "Hunters"),
        ("What was special about his body?", "He was lame", "He was blind", "He had three heads", "He was a giant"),
        ("Who threw him down from Olympus?", "Hera or Zeus", "Poseidon", "Ares", "Apollo"),
        ("What did he make for Zeus?", "The thunderbolts", "The trident", "The lyre", "The caduceus"),
        ("What was the Roman name of Hephaestus?", "Vulcan", "Neptune", "Pluto", "Saturn"),
    ]),
    ("Hermes", [
        ("Hermes was the god of what?", "Trade and messengers", "War", "Wisdom", "Fire"),
        ("What did he wear on his feet?", "Winged sandals", "Golden chains", "Iron sandals", "Nothing"),
        ("What was the name of his staff?", "The caduceus", "The thyrsus", "The scepter", "The trident"),
        ("Who was his mother?", "Maia", "Leto", "Hera", "Rhea"),
        ("Whom did he guide to the underworld?", "The souls of the dead", "Sailors", "Warriors", "Kings"),
    ]),
    ("Dionysus", [
        ("Dionysus was the god of what?", "Wine", "Wisdom", "War", "The sea"),
        ("Who was his mother?", "Semele", "Leto", "Demeter", "Hera"),
        ("Which staff topped with a pine cone did he carry?", "The thyrsus", "The caduceus", "The scepter", "The trident"),
        ("Which plant was a symbol of Dionysus?", "The vine", "The olive", "The laurel", "Wheat"),
        ("Which art was born from his festivals?", "Theatre", "Painting", "Architecture", "Sculpture"),
    ]),
]

letters = ["a", "b", "c", "d"]

print("GODS OF OLYMPUS QUIZ")
print("Get 5/5 to unlock the next god.")

for god in GODS:                       # loop 1: one turn for each god
    name = god[0]
    questions = god[1]

    passed = False
    while passed == False:             # repeat this god until 5/5
        print()
        print( name )
        score = 0

        for q in questions:            # loop 2: one turn for each question
            correct = q[1]
            answers = [q[1], q[2], q[3], q[4]]
            random.shuffle(answers)    # mix the answers

            print()
            print(q[0])
            print("a) " + answers[0])
            print("b) " + answers[1])
            print("c) " + answers[2])
            print("d) " + answers[3])

            choice = input("Answer (a/b/c/d): ")
            while choice not in letters:           # only accept a, b, c or d
                choice = input("Type a, b, c or d: ")

            if answers[letters.index(choice)] == correct:
                print("Correct!")
                score = score + 1
            else:
                print("Wrong! Correct answer: " + correct)

        print()
        print("Score: " + str (score) + "/5")
        if score == 5:
            print(name + " unlocked!")
            passed = True
        else:
            print("You need 5/5. Try again.")

print()
print("You completed all 12 gods of Olympus!")
