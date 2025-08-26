"""
Assignment 1: Design Your Own Class!

We will model a simple device system:
- Base class: Device
- Child class: Smartphone (inherits from Device)

Concepts shown:
- Attributes (data about an object)
- Methods (behaviors/actions)
- Constructors (__init__) to initialize object state
- Encapsulation (private attribute for PIN, controlled access)
- Inheritance (Smartphone extends Device)
- Polymorphism (Smartphone overrides status() from Device)
"""

# 1) Define a base class: Device
class Device:
    # The constructor initializes common device attributes
    def __init__(self, name: str, brand: str, battery_capacity: int):
        # Store the name (e.g., "My Gadget")
        self.name = name
        # Store the brand (e.g., "TechCorp")
        self.brand = brand
        # Store battery capacity in mAh (e.g., 5000)
        self.battery_capacity = battery_capacity
        # Protected-like attribute: power state (False means OFF)
        # (Convention: single underscore _ indicates "internal use")
        self._powered_on = False

    # Turn the device on
    def power_on(self) -> None:
        self._powered_on = True

    # Turn the device off
    def power_off(self) -> None:
        self._powered_on = False

    # Report the basic status of the device
    def status(self) -> str:
        # This method can be overridden by child classes (polymorphism)
        state = "ON" if self._powered_on else "OFF"
        return f"[Device] {self.brand} {self.name} | Battery: {self.battery_capacity}mAh | State: {state}"


# 2) Define a child class: Smartphone
#    - Inherits from Device
#    - Adds more attributes and behaviors
#    - Demonstrates encapsulation with a private PIN
class Smartphone(Device):
    def __init__(self, name: str, brand: str, battery_capacity: int, os: str, storage_gb: int, pin: str):
        # Call the parent class constructor to set base attributes
        super().__init__(name, brand, battery_capacity)

        # Extra attributes specific to smartphones
        self.os = os  # e.g., "Android" or "iOS"
        # We'll use a property to validate storage value
        self._storage_gb = None
        self.storage_gb = storage_gb  # triggers the setter below

        # Encapsulation: a private attribute (name-mangled)
        # Double underscore __ makes it harder to access from outside
        self.__pin = pin
        # Track whether the phone is locked
        self._locked = True
        # Keep a simple list of "installed apps"
        self.apps = []

    # Property getter for storage (safe access)
    @property
    def storage_gb(self) -> int:
        return self._storage_gb

    # Property setter for storage (validation logic)
    @storage_gb.setter
    def storage_gb(self, value: int) -> None:
        # Ensure storage is a positive integer
        if not isinstance(value, int) or value <= 0:
            raise ValueError("storage_gb must be a positive integer")
        self._storage_gb = value

    # Method to unlock the phone using the PIN (encapsulation in action)
    def unlock(self, pin_attempt: str) -> bool:
        # Compare the attempt to the private __pin
        if pin_attempt == self.__pin:
            self._locked = False
            return True
        return False

    # Method to lock the phone
    def lock(self) -> None:
        self._locked = True

    # Install an app (only allowed if the phone is unlocked and powered on)
    def install_app(self, app_name: str) -> str:
        if self._locked:
            return "Phone is locked. Unlock to install apps."
        if not self._powered_on:
            return "Phone is OFF. Power ON to install apps."
        self.apps.append(app_name)
        return f"Installed: {app_name}"

    # Take a photo (a fun example method)
    def take_photo(self) -> str:
        if self._locked:
            return "Unlock phone to open Camera."
        if not self._powered_on:
            return "Power ON to take a photo."
        return "📸 *Click!* Photo taken."

    # Make a call (another behavior)
    def make_call(self, number: str) -> str:
        if self._locked:
            return "Unlock phone to make a call."
        if not self._powered_on:
            return "Power ON to make a call."
        return f"Calling {number}…"

    # Polymorphism: override the base status() method to show richer details
    def status(self) -> str:
        # We extend the base behavior with OS, storage, lock state, and app count
        base_state = "ON" if self._powered_on else "OFF"
        lock_state = "Locked" if self._locked else "Unlocked"
        return (
            f"[Smartphone] {self.brand} {self.name} | OS: {self.os} | Storage: {self.storage_gb}GB | "
            f"State: {base_state} | {lock_state} | Apps: {len(self.apps)}"
        )


# --------------------------------
# 3) Demo code (only runs when file is executed directly)
# --------------------------------
if __name__ == "__main__":
    # Create a Smartphone object with unique values (constructor in action)
    phone = Smartphone(
        name="Galaxy Z",
        brand="TechCorp",
        battery_capacity=4800,
        os="Android",
        storage_gb=256,
        pin="1234"
    )

    # Check initial status (should be OFF and Locked)
    print(phone.status())

    # Try to take a photo while locked (should be blocked)
    print(phone.take_photo())

    # Power ON the phone
    phone.power_on()
    print(phone.status())

    # Attempt wrong PIN
    print("Unlock attempt (0000):", phone.unlock("0000"))
    print(phone.status())

    # Attempt correct PIN
    print("Unlock attempt (1234):", phone.unlock("1234"))
    print(phone.status())

    # Install an app and take a photo now that it's on and unlocked
    print(phone.install_app("Maps"))
    print(phone.take_photo())
    print(phone.make_call("+254-700-000-000"))
    print(phone.status())

    # Lock it again (encapsulation still holds the PIN privately)
    phone.lock()
    print(phone.status())
