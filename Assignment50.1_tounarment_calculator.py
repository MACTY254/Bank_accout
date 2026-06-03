# This program calculates scores for four teams that played 3 games
def get_scores(num_teams, num_games):
    scores = []
    for team in range(num_teams):
        team_scores = []
        print(f"\nEnter the score for Team {team + 1}: ")
        for game in range(num_games):
            score = int(input(f"The game score is: {game + 1}: "))
            team_scores.append(score)
        scores.append(team_scores)
    return scores
def calculate_average(scores):
    #Calculate average score for each team
    averages = []
    for team_scores in scores:
        avg = sum(team_scores) / len(team_scores)
        averages.append(avg)
    return averages
def find_winner(averages):
    #Return winning team number and their average score
    max_avg = max(averages)
    winning_team = averages.index(max_avg) + 1
    return winning_team, max_avg
def main():
    num_teams = 4
    num_games = 3
    #Display scores
    print("\nAll team scores are: ")
    scores = get_scores(num_teams, num_games)
    #Print averages
    averages = calculate_average(scores)
    print("\nAverage scores:")
    for i in range(num_teams):
        print(f"Team {i + 1}: {averages[i]:.2f}")
        #Display winner
        winner, max_avg = find_winner(averages)
    print(f"\nThe winning team is Team {winner} with the average score of {max_avg:.2f}")
if __name__ == "__main__":
    main()
