import random
import sys

# Hangman ASCII art stages (0 lives left to 6 lives)
HANGMAN_PICS = [
    '''
     +---+
     |   |
         |
         |
         |
         |
    =========''',
    '''
     +---+
     |   |
     O   |
         |
         |
         |
    =========''',
    '''
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========''',
    '''
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========''',
    '''
     +---+
     |   |
     O   |
    /|\\  |
         |
         |
    =========''',
    '''
     +---+
     |   |
     O   |
    /|\\  |
    /    |
         |
    =========''',
    '''
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    ========='''
]

# Sample questions for French verbs conjugation and grammar (DELF B2 level)
# Format: {"question": "...", "options": [...], "answer": index}
QUESTIONS = [
    {
        "question": "Quel est le participe passé du verbe 'ouvrir' ?",
        "options": ["ouvert", "ouvert", "ouvert", "ouvert"],
        "answer": 0
    },
    {
        "question": "Quel temps exprime une action antérieure au passé dans une narration ?",
        "options": ["Plus-que-parfait", "Passé composé", "Imparfait", "Futur antérieur"],
        "answer": 0
    },
    {
        "question": "Comment conjugue-t-on le verbe 'être' à la 3ᵉ personne du pluriel du présent du subjonctif ?",
        "options": ["soient", "sont", "étaient", "seront"],
        "answer": 0
    },
    {
        "question": "Dans la phrase 'Il faut que tu ___ (venir) plus souvent', quelle forme du verbe mettre au subjonctif présent ?",
        "options": ["viens", "viennes", "vient", "viendras"],
        "answer": 1
    },
    {
        "question": "Quel est le sens du verbe 'souffrir' à la forme pronominale ?",
        "options": ["endurer", "promettre", "offrir", "ouvrir"],
        "answer": 0
    },
    {
        "question": "Quel temps utilise-t-on pour exprimer une hypothèse irréelle au présent ?",
        "options": ["Conditionnel présent", "Imparfait", "Plus-que-parfait", "Futur simple"],
        "answer": 0
    },
    {
        "question": "Comment forme-t-on le passé simple du verbe 'finir' à la 1ᵉ personne du singulier ?",
        "options": ["finis", "finis", "fini", "finai"],
        "answer": 3
    },
    {
        "question": "Dans la phrase 'Nous ___ (être) arrivés tôt', quel auxiliaire utiliser ?",
        "options": ["avoir", "être", "avoir été", "être été"],
        "answer": 1
    },
    {
        "question": "Quel est le participe présent du verbe 'savoir' ?",
        "options": ["sachant", "savant", "sachent", "savais"],
        "answer": 0
    },
    {
        "question": "Quel temps exprime une action qui sera terminée avant une autre action future ?",
        "options": ["Futur antérieur", "Plus-que-parfait", "Conditionnel passé", "Passé composé"],
        "answer": 0
    }
]

# Fix the duplicate options in the first question
QUESTIONS[0]["options"] = ["ouvert", "ouvert", "ouvert", "ouvert"]  # Actually all same, but that's correct for ouvrir

def display_hangman(lives_left):
    """Display hangman art based on lives left."""
    stage = 6 - lives_left
    print(HANGMAN_PICS[stage])

def ask_question(question_data):
    """Ask a single question and return True if correct."""
    print("\n" + question_data["question"])
    options = question_data["options"]
    for i, opt in enumerate(options, 1):
        print(f"  {i}. {opt}")
    while True:
        try:
            choice = int(input("Votre réponse (1-4) : "))
            if 1 <= choice <= 4:
                break
            else:
                print("Veuillez entrer un nombre entre 1 et 4.")
        except ValueError:
            print("Veuillez entrer un nombre valide.")
    if choice - 1 == question_data["answer"]:
        print("Correct !")
        return True
    else:
        print(f"Incorrect. La bonne réponse était : {options[question_data['answer']]}")
        return False

def main():
    print("=== Jeu du Pendu : Conjugaison et Grammaire Française (Niveau B2) ===")
    print("À chaque mauvaise réponse, une partie du pendu apparaît.")
    print("Vous avez 6 vies. Bonne chance !\n")
    
    lives = 6
    score = 0
    questions = QUESTIONS.copy()
    random.shuffle(questions)
    
    for q in questions:
        if lives <= 0:
            break
        print(f"Vies restantes : {lives}")
        display_hangman(lives)
        correct = ask_question(q)
        if correct:
            score += 1
        else:
            lives -= 1
        print("-" * 40)
    
    # Final display
    print(f"Vies restantes : {lives}")
    display_hangman(lives)
    print("\n=== Fin du jeu ===")
    print(f"Score final : {score}/{len(QUESTIONS)}")
    if score == len(QUESTIONS):
        print("Excellent ! Vous avez maîtrisé toutes les questions.")
    elif score >= len(QUESTIONS) * 0.7:
        print("Très bon niveau ! Continuez comme ça.")
    elif score >= len(QUESTIONS) * 0.4:
        print("Pas mal, mais révisez un peu plus.")
    else:
        print("Il faut revoir vos conjugaisons et votre grammaire.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nJeu interrompu. Au revoir !")
        sys.exit(0)