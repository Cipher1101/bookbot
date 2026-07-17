import sys

if len(sys.argv) >= 2:
     pass
else:
     print("Usage: python3 main.py <path_to_book>")
     sys.exit(1)  

def main():
        filepath = sys.argv[1]
        text: str = get_book_text(filepath)
        num_words = get_num_words(text)
        character_count = get_character_count(text)
        sorted_count = chars_dict_to_sorted_list(character_count)

        print_report(filepath, num_words, sorted_count)
        (print)
        
        

def get_book_text(filepath) -> str:
        
        with open(filepath) as file:
            file_contents = file.read()
        
            return file_contents
        
def print_report(filepath: str, num_words: str, sorted_count: list[tuple[str, int]]):

        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {filepath}")
        print("----------- Word Count ----------")
        print(f"Found {num_words} total words")
        print("--------- Character Count -------")
        for i in sorted_count:
               if i[0].isalpha():
                      print(f"{i[0]}: {i[1]}")
                      
               else:
                      continue
               
        print("============= END ===============")
        
from stats import get_num_words, get_character_count, chars_dict_to_sorted_list

main()