import unittest
import Project_Module as pm   # this is just to shorten the "Project_Module"'s name


class TestDrinkCalculator(unittest.TestCase):

    
    def test_calculate_time_left_positive(self):
        """Test the calculation during this instance: Exactly enough spare time remaining between obtaining the drink and arriving to the user's destination."""
        
        result = pm.calculate_time_left(30, 10, 5, 5)
        # Total: 30 mins, Travel: 10 mins, Drink: 5 mins, Early: 5 mins, Mandatory Water: 5 mins
        
        self.assertEqual(result, 5)
        # Total time needed = 10 + 5 + 5 + 5 = 25 mins. Time left = 30 - 25 = 5 mins.


    def test_calculate_time_left_negative(self):
        """Test the calculation during this instance: There is a clear time deficit."""
        
        result = pm.calculate_time_left(15, 10, 5, 5)
        # Total: 15 mins, Travel: 10 mins, Drink: 5 mins, Early: 5 mins, Mandatory Water: 5 mins

        self.assertEqual(result, -10)
        # Total time needed = 25 mins. Time left = 15 - 25 = -10 mins.


    def test_suggested_adjustments_sacrifice_early(self):
        """Test the calculations & suggestions framework during this instance: Sacrificing early arrival satisfies the deficiency completely."""
        output = pm.suggested_adjustments(
            walk_min=10, 
            early_min=5, 
            deficiency=3, 
            destination="Geisel Library", 
            drink="Iced Matcha Latte w/ almond milk"
        )

        self.assertIn("however if you decide to be 2 minutes early", output)
        # used as verification that the calculation phrase has generated the correct string according to the suggestion.

    def test_suggested_adjustments_no_suggestable_plan(self):
        """Test the calculations & suggestions framework during this instance: No adjustment parameters include enough minutes to allow the schedule to include time for a sweet treat drink."""
        output = pm.suggested_adjustments(
            walk_min=5, 
            early_min=2, 
            deficiency=20, 
            destination="Office", 
            drink="Chai"
        )
        self.assertIn("Treat yourself tomorrow!", output)
            # This method performs the evaluation by checking if the expected_phrase exists somewhere inside the generated string. Test will pass with an ok status.
        

if __name__ == '__main__':
    # Python has set __name__ to "__main__" because the file is executed directly.
    unittest.main()
    # This is the "Execution block" thru. a standard Python pattern. The entire file is scanned, identifies classes inheriting from unittest.TestCase, locates all the  4 methods starting with test_, runs them, tracks the results, and outputs the final testing summary report.