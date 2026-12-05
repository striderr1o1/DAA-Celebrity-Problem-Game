
def check_celebrity(n, person_list):
    if n == 1:
        return person_list[0]
    person_a = person_list[0]
    person_b = person_list[1]
    if does_A_know_B(person_a, person_b) == True:
        discarded = person_a 
        person_list.remove(person_a)
    else:
        discarded = person_b 
        person_list.remove(person_b)

    celebrity = check_celebrity(n-1, person_list)
    if (discarded_person_knows_returned_celebrity(discarded, celebrity) == True):
        response = returned_celebrity_knows_discarded_person(discarded, celebrity)
        if (response == False):
            return celebrity
        return {
                "person": "none",
                "knows": []
                }
    else:
        return {
                "person": "none",
                "knows": []
                }
    

def does_A_know_B(person_a, person_b):
    if person_b["person"] in person_a["knows"]:
        return True
    return False

def discarded_person_knows_returned_celebrity(discarded_person, celebrity):
    if celebrity["person"] in discarded_person["knows"]:
        return True
    return False

def returned_celebrity_knows_discarded_person(discarded_person, celebrity):
    if discarded_person["person"] in celebrity["knows"]:
        return True
    return False
    return
#person_list = [
#        {
#            "person": "A",
#            "knows": ["B", "C", "D"]
#        },
#        {
#            "person": "B",
#            "knows": ["A", "C", "D"]
#        },
#        {
#            "person": "C",
#            "knows": []
#        },
#        {
#            "person": "D",
#            "knows": ["B", "C"]
#        }
#        ]
#
#response = check_celebrity(4, person_list)
#print(response)

total_people = input("Enter amount of people: ")
celeb_index = input("Enter celebrity index: ")
#celeb_index = celeb_index - 1
person_list = []

for i in range(0, int(total_people)):
    json = {
            "person": f"{i}",
            "knows": [str(j) for j in range(0, int(total_people)) if i != int(celeb_index)]
            }
    person_list.append(json)

#print(person_list)

celebrity = check_celebrity(len(person_list), person_list)
print(celebrity)
