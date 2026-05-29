class WorkoutTracker:
    def __init__(self):
        self.workouts = []

    def add_workout(self, name, date, duration, intensity):
        self.workouts.append({
            'name': name,
            'date': date,
            'duration': duration,
            'intensity': intensity
        })

    def view_workouts(self):
        for workout in self.workouts:
            print(f"Name: {workout['name']}, Date: {workout['date']}, Duration: {workout['duration']}, Intensity: {workout['intensity']}")

    def delete_workout(self, name):
        for workout in self.workouts:
            if workout['name'] == name:
                self.workouts.remove(workout)
                print(f"Workout {name} deleted")
                return
        print(f"Workout {name} not found")

    def update_workout(self, name, date=None, duration=None, intensity=None):
        for workout in self.workouts:
            if workout['name'] == name:
                if date:
                    workout['date'] = date
                if duration:
                    workout['duration'] = duration
                if intensity:
                    workout['intensity'] = intensity
                print(f"Workout {name} updated")
                return
        print(f"Workout {name} not found")

def main():
    tracker = WorkoutTracker()
    while True:
        print("1. Add workout")
        print("2. View workouts")
        print("3. Delete workout")
        print("4. Update workout")
        print("5. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            name = input("Enter workout name: ")
            date = input("Enter workout date: ")
            duration = input("Enter workout duration: ")
            intensity = input("Enter workout intensity: ")
            tracker.add_workout(name, date, duration, intensity)
        elif choice == "2":
            tracker.view_workouts()
        elif choice == "3":
            name = input("Enter workout name to delete: ")
            tracker.delete_workout(name)
        elif choice == "4":
            name = input("Enter workout name to update: ")
            date = input("Enter new workout date (press enter to skip): ")
            duration = input("Enter new workout duration (press enter to skip): ")
            intensity = input("Enter new workout intensity (press enter to skip): ")
            tracker.update_workout(name, date or None, duration or None, intensity or None)
        elif choice == "5":
            break
        else:
            print("Invalid option")

if __name__ == "__main__":
    main()