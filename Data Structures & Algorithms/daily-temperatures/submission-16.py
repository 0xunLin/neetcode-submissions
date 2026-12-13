# O(n) time because the while loop goes through in adding and then removing a day's index and temp only once, O(n) space complexity
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        answer_list = [0]*len(temperatures)
        waiting_list = []
        for today_index, today_temp in enumerate(temperatures):
            while waiting_list and today_temp>temperatures[waiting_list[-1]]:
                past_index = waiting_list.pop()
                answer_list[past_index] = today_index-past_index
            waiting_list.append(today_index)
        return answer_list