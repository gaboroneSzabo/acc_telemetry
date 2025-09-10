with open("./data.txt") as f:
    lines = f.readlines()
    original_elo = []
    for i in range(0, len(lines)):
        if (i - 1) % 5 == 0:
            elo = int(lines[i].split(" ")[1])
            increment = int(lines[i].split(" ")[2][1:-1])
            original_elo.append(elo - increment)
            
            
sof = sum(original_elo) / len(original_elo)


def calculate_elo_changes(sof, iratings, finish_positions, k=30):
    """
    Calculate new iRatings based on Strength of Field (SOF) and finish positions.
    
    Parameters:
    sof (float): Strength of Field, average iRating of all participants.
    iratings (list): List of current iRating values for all drivers.
    finish_positions (list): List of finish positions, indexed the same as iratings.
                             Lower numbers mean better placement (1 = 1st place).
    k (float): K-factor (determines how much iRating can change per race).
    
    Returns:
    list: New iRating values for each driver after the race.
    """
    n = len(iratings)
    new_iratings = iratings[:]
    expected_scores = []
    
    # Calculate expected score for each driver
    for i in range(n):
        expected = 0
        for j in range(n):
            if i != j:
                # Expected score formula: E = 1 / (1 + 10^((Opponent - Current) / 400))
                expected += 1 / (1 + 10 ** ((iratings[j] - iratings[i]) / 400))
        expected_scores.append(expected / (n - 1))  # Average expected score
        
    print(expected_scores)
    
    # Calculate new iRatings based on actual performance
    for i in range(n):
        # Actual score: Proportion of drivers the current driver finished ahead of
        actual_score = (n - finish_positions[i]) / (n - 1)
        # Elo change: ΔiRating = K * (Actual - Expected)
        delta = k * (actual_score - expected_scores[i])
        new_iratings[i] += delta
    
    return new_iratings

# Example usage
sof = sof  # Example Strength of Field
iratings = original_elo  # Current iRating values of participants
finish_positions = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]  # Finish positions (1 = 1st place, etc.)

new_iratings = calculate_elo_changes(sof, iratings, finish_positions)
#print("New iRatings:", new_iratings)