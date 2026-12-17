def can_jump(nums):
    max_reach = 0  # अब तक हम ज़्यादा से ज़्यादा किस इंडेक्स तक पहुँच सकते हैं
    last_index = len(nums) - 1

    for i, jump in enumerate(nums):
        # अगर हम ऐसी जगह पहुँच गए जहाँ तक हमारी पहुँच ही नहीं थी -> फँस गए!
        if i > max_reach:
            return False

        # अपनी अधिकतम पहुँच (max_reach) अपडेट करो
        max_reach = max(max_reach, i + jump)

        # अगर आखिरी इंडेक्स तक पहुँच गए, तो आगे चेक करने की ज़रूरत नहीं
        if max_reach >= last_index:
            return True

    return True

# Test Cases
print("Can jump [2, 3, 1, 1, 4]:", can_jump([2, 3, 1, 1, 4]))  # Expected: True
print("Can jump [3, 2, 1, 0, 4]:", can_jump([3, 2, 1, 0, 4]))  # Expected: False
print("Can jump [0]:            ", can_jump([0]))              # Expected: True (पहले से आखिरी पर हैं)