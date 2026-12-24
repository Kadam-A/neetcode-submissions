class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        # what is basecase?
        # all choices used up so at end of nums list
        # menaing exhuasted all options

        # what are choices
        # [choose number form nums list]
            # what are constraints
            # cannot have duplicate num in list
            
        # make choice

        #choose a number 

        # go deeper
        # recurse deeper usign that number

        # undo choice
        # remove current choice and continue in loop

        # so for all elements in the for lloop they each will have a go deeper
        # using the element case adn a case whern not using it
        self.all_subsets = []

        def find_subsets(subset, index=0):

            if index == len(nums):
                self.all_subsets.append(subset)
                return
                

            for i in range(index, len(nums)):

                # make choice
                subset.append(nums[i])
                find_subsets(subset[:],i+1)
                subset.pop() # undo most recent choice

            self.all_subsets.append(subset)
            return 
            

                
        find_subsets([],0)
        return self.all_subsets