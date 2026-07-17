def get_num_words(text: str) -> int:
       
                         
        words = text.split()
        num_words: int = len(words)

        return num_words

def get_character_count(text: str) -> dict[str, int]:
        
        character_totals = {}
        lowercase = text.lower()
        
        for i in lowercase:
                if i not in character_totals:
                        character_totals[i] = 1
                else:
                        character_totals[i] += 1
        
        return character_totals

def sort_on(character_tuple: tuple[str, int]) -> int:
        return character_tuple[1]

def chars_dict_to_sorted_list(character_totals: dict [str, int]) -> list[tuple[str, int]]:
        
        unsorted_list = []

        for i in character_totals:
                character_tuple = (i, character_totals[i])
                unsorted_list.append(character_tuple)

        sorted_list = sorted(unsorted_list, reverse=True, key=sort_on)

        return sorted_list

