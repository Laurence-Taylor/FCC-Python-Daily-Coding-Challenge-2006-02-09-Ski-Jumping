def ski_jump_medal(distance_points, style_points, wind_comp, k_point_bonus):
    # Create list of Jumpers Score
    jumpers_scores = [165.5, 172.0, 158.0, 180.0, 169.5, 175.0, 162.0, 170.0]
    # Calculate your score
    your_score = distance_points + style_points + wind_comp + k_point_bonus
    # Insert your score in the list of jumpers Score
    jumpers_scores.append(your_score)
    # Sort list jumper scores from max to min
    jumpers_scores.sort(reverse=True)
    # Return your place according your position in the list.
    if jumpers_scores[0] == your_score:
        return "Gold"
    elif jumpers_scores[1] == your_score:
        return "Silver"
    elif jumpers_scores[2] == your_score:
        return "Bronze"
    else:
        return "No Medal"

if __name__ == '__main__':
    print(ski_jump_medal(125.0, 58.0, 0.0, 6.0))
    print()
    print(ski_jump_medal(119.0, 50.0, 1.0, 4.0))
    print()
    print(ski_jump_medal(122.0, 52.0, -1.0, 4.0))