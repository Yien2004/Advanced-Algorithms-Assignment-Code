# Question 2: Graph

from typing import Dict, Set, TypeVar, Generic, List

T = TypeVar('T')

# Graph Data Structure (Generic, reusable) 
class DirectedGraph(Generic[T]):
    def __init__(self):
        self.graph: Dict[T, Set[T]] = {}

    def addVertex(self, vertex: T):
        if vertex not in self.graph:
            self.graph[vertex] = set()

    def addEdge(self, src: T, dest: T):
        if src not in self.graph:
            self.addVertex(src)
        if dest not in self.graph:
            self.addVertex(dest)
        self.graph[src].add(dest)

    def listOutgoingAdjacentVertex(self, vertex: T) -> List[T]:
        return list(self.graph.get(vertex, []))

    def listIncomingAdjacentVertex(self, vertex: T) -> List[T]:
        followers = []
        for v, edges in self.graph.items():
            if vertex in edges:
                followers.append(v)
        return followers

# Person Entity
class Person:
    def __init__(self, name: str, biography: str, privacy: str = 'U'):
        # privacy: 'U' = public, 'P' = private
        self.name = name
        self.biography = biography
        self.privacy = privacy

    def getName(self):
        return self.name

    def getBiography(self):
        return self.biography

    def getPrivacy(self):
        return self.privacy

    def __str__(self):
        return self.name

# SlowGram Social Graph
class SlowGram:
    def __init__(self):
        self.mygraph = DirectedGraph[Person]()
        self.people: List[Person] = []

    def add_person(self, person: Person):
        self.people.append(person)
        self.mygraph.addVertex(person)

    def add_follow(self, follower: Person, followee: Person):
        self.mygraph.addEdge(follower, followee)

    def display_all_names(self):
        print("========================================")
        print("View All Profile Names:")
        print("========================================")
        for i, p in enumerate(self.people, start=1):
            print(f"{i}) {p.getName()}")
        print()

    def display_profile(self, index: int):
        person = self.people[index - 1]
        print("========================================")
        print("View Details for Any Profile:")
        print("========================================")
        print(f"Name: {person.getName()}")
        if person.getPrivacy() == 'U':
            print(f"Biography: {person.getBiography()}")
        else:
            print(f"{person.getName()} has a private biography.")
        print()

    def view_followers(self, index: int):
        person = self.people[index - 1]
        print("========================================")
        print("View Followers for Any Profile:")
        print("========================================")
        followers = self.mygraph.listIncomingAdjacentVertex(person)
        if followers:
            print("Follower List:")
            for f in followers:
                print(f"- {f.getName()}")
        else:
            print("No followers found.")
        print()

    def view_following(self, index: int):
        person = self.people[index - 1]
        print("========================================")
        print("View Followed Accounts for Any Profile:")
        print("========================================")
        following = self.mygraph.listOutgoingAdjacentVertex(person)
        if following:
            print("Following List:")
            for f in following:
                print(f"- {f.getName()}")
        else:
            print("Not following anyone.")
        print()

# Build Sample Graph
def build_sample_graph():
    gram = SlowGram()

    # Create 5–10 users
    karen = Person("Karen", "Love food and cats!", "U")
    susy = Person("Susy", "Just a normal person", "U")
    brian = Person("Brian", "Music producer", "P")
    calvin = Person("Calvin", "Tech enthusiast and gamer", "U")
    elon = Person("Elon", "Space and cars lover", "U")

    for p in [karen, susy, brian, calvin, elon]:
        gram.add_person(p)

    # Create connections (follows)
    gram.add_follow(karen, susy)
    gram.add_follow(karen, brian)
    gram.add_follow(karen, elon)
    gram.add_follow(elon, karen)
    gram.add_follow(elon, calvin)
    gram.add_follow(brian, karen)
    gram.add_follow(brian, susy)

    return gram

# Main CLI
def main():
    gram = build_sample_graph()

    while True:
        print("***************************************************")
        print("Welcome to SlowGram, Your New Social Media App:")
        print("***************************************************")
        print("1. View names of all profiles")
        print("2. View details for any profiles")
        print("3. View followers of any profiles")
        print("4. View followed accounts of any profiles")
        print("5. Quit")
        print("***************************************************")

        choice = input("Enter your choice (1 - 5): ").strip()

        if choice == "1":
            gram.display_all_names()
        elif choice == "2":
            gram.display_all_names()
            idx = int(input("Select whose profile to view (1 - 5): "))
            gram.display_profile(idx)
        elif choice == "3":
            gram.display_all_names()
            idx = int(input("Select whose profile to view followers (1 - 5): "))
            gram.view_followers(idx)
        elif choice == "4":
            gram.display_all_names()
            idx = int(input("Select whose profile to view followed accounts (1 - 5): "))
            gram.view_following(idx)
        elif choice == "5":
            print("Thank you for using SlowGram!")
            break
        else:
            print("Invalid choice, please try again.\n")

if __name__ == "__main__":
    main()
