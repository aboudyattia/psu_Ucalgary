# Main file

from test import *
if __name__ == "__main__":
    if test_function() == 1:
        print("All tests passed!")
    else:
        print("Some tests failed.")