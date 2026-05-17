from abc import ABC, abstractmethod

# Constants for readability
COOPERATE = 0
DEFECT = 1

# Make sure to inherit from ABC (Abstract Base Class)
class Bot(ABC):
    def __init__(self, name="Bot"):
        self.name = name
        self.score = 0
        self.history = [] # Tracks this bot's past moves

    @abstractmethod
    def response(self, opponent_history): 
        # We pass opponent_history so strategies like Tit-for-Tat can work
        pass

class AlwaysCooperate(Bot):
    def response(self, opponent_history):
        return COOPERATE
    
class AlwaysDefect(Bot):
    def response(self, opponent_history): 
        return DEFECT

# Added Tit for Tat since you had it in your comments!
class TitForTat(Bot):
    def response(self, opponent_history):
        # Cooperate on the first turn
        if not opponent_history:
            return COOPERATE
        # Otherwise, copy what the opponent did last turn
        return opponent_history[-1]

class Match:
    @staticmethod
    def run_match(bot1, bot2, rounds=100): 
        for _ in range(rounds):
            # 1. Ask both bots for their move. We pass the OTHER bot's history.
            b1_move = bot1.response(bot2.history)
            b2_move = bot2.response(bot1.history)

            # 2. Save their moves into their own history logs
            bot1.history.append(b1_move)
            bot2.history.append(b2_move)

            # 3. Assign points based on the Prisoner's Dilemma payoff matrix
            if b1_move == COOPERATE and b2_move == COOPERATE: 
                # Both cooperate
                bot1.score += 3
                bot2.score += 3
            elif b1_move == COOPERATE and b2_move == DEFECT:
                # Bot 1 gets suckered, Bot 2 gets temptation payout
                bot1.score += 0
                bot2.score += 5
            elif b1_move == DEFECT and b2_move == COOPERATE:
                # Bot 1 gets temptation payout, Bot 2 gets suckered
                bot1.score += 5
                bot2.score += 0    
            elif b1_move == DEFECT and b2_move == DEFECT:
                # Both defect (This was missing from your original code!)
                bot1.score += 1
                bot2.score += 1

        # 4. Determine and return the winner
        print(f"Final Score -> {bot1.name}: {bot1.score} | {bot2.name}: {bot2.score}")
        
        if bot1.score > bot2.score:
            return bot1.name
        elif bot2.score > bot1.score:
            return bot2.name
        else:
            return "Tie"

def main(): 
    # Create our bots
    bot1 = AlwaysCooperate("Alice (Cooperator)")
    bot2 = AlwaysDefect("Bob (Defector)")
    bot3 = TitForTat("Charlie (Tit-for-Tat)")

    print("--- Match 1: Cooperator vs Defector ---")
    winner1 = Match.run_match(bot1, bot2)
    print(f"Winner: {winner1}\n")

    # Re-initialize the Cooperator so she starts with 0 points and empty history
    bot1 = AlwaysCooperate("Alice (Cooperator)")
    
    print("--- Match 2: Cooperator vs Tit-for-Tat ---")
    winner2 = Match.run_match(bot1, bot3)
    print(f"Winner: {winner2}\n")

if __name__ == "__main__": 
    main()