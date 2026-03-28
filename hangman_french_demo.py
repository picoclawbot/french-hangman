"""
Demo version of the French Hangman game showing how it would work
This version simulates gameplay with predetermined answers for demonstration
"""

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

def display_hangman(lives_left):
    """Return hangman art based on lives left."""
    stage = 6 - lives_left
    return HANGMAN_PICS[stage]

def simulate_game():
    """Simulate a game with mixed correct/incorrect answers for demonstration."""
    print("=== Jeu du Pendu : Conjugaison et Grammaire Française (Niveau B2) ===")
    print("À chaque mauvaise réponse, une partie du pendu apparaît.")
    print("Vous avez 6 vies. Bonne chance !\n")
    
    lives = 6
    score = 0
    questions = QUESTIONS.copy()
    random.shuffle(questions)
    
    # Simulate answers: Correct, Incorrect, Correct, Correct, Incorrect, etc.
    simulated_answers = [True, False, True, True, False, True, False, True, True, False]
    
    for i, q in enumerate(questions):
        if lives <= 0:
            break
            
        print(f"Vies restantes : {lives}")
        print(display_hangman(lives))
        print("\n" + q["question"])
        options = q["options"]
        for j, opt in enumerate(options, 1):
            print(f"  {j}. {opt}")
        
        # Use simulated answer
        correct = simulated_answers[i] if i < len(simulated_answers) else False
        
        if correct:
            print("Correct !")
            score += 1
        else:
            print(f"Incorrect. La bonne réponse était : {options[q['answer']]}")
            lives -= 1
        print("-" * 40)
    
    # Final display
    print(f"Vies restantes : {lives}")
    print(display_hangman(lives))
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
    simulate_game()