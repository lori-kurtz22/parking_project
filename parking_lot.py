# 11/20/25

class ParkingLot:
    """
    Represents an individual parking lot that tracks vehicles entering and exiting,
    and determines when the lot is closed (at 80% or more filled).
    """
    # threshold for "closed"
    CLOSED_THRESHOLD = 80.0 

    def __init__(self, capacity: int, name: str = "test"):
        """Initializes a parking lot with given capacity and optional name."""
        self.name = name
        self.capacity = capacity
        self.vehicles = 0
        self.minutes_closed = 0
        self.last_timestamp = 0
        self.is_closed = False

    def getName(self)->str:
        """Returns the name of the lot."""
        return self.name

    def getNumberOfSpotsRemaining(self)->int:
        """Returns number of available parking spaces."""
        return self.capacity - self.vehicles

    def getPercentFull(self)->float:
        """Returns percent of lot filled."""
        return (self.vehicles / self.capacity) * 100

    def isClosed(self)->bool:
        """Returns True if lot is filled at 80% or more."""
        return self.getPercentFull() >= self.CLOSED_THRESHOLD

    def markVehicleEntry(self, timestamp: int):
        """
        Registers a vehicle entering at given timestamp.
        """
        # ignore if timestamp less than previous
        if timestamp < self.last_timestamp:
            return
        # if closed, update minutes closed with the difference between given and last timestamp
        if self.is_closed:
            self.minutes_closed += (timestamp - self.last_timestamp)

        # Update vehicle count
        self.vehicles += 1
        # update last timestamp
        self.last_timestamp = timestamp
        # evaluate and update status (open | closed)
        self.is_closed = self.isClosed()

    def markVehicleExit(self, timestamp: int):
        """
        Register a vehicle exiting at a given timestamp.
        """
        # ignore if timestamp less than previous
        if timestamp < self.last_timestamp:
            return
        # if closed, update minutes closed with the difference between given and last timestamp
        if self.is_closed:
            self.minutes_closed += (timestamp - self.last_timestamp)

        # Update vehicle count
        self.vehicles -= 1
        # update last timestamp
        self.last_timestamp = timestamp
        # evaluate and update status (open | closed)
        self.is_closed = self.isClosed()

    def getMinutesClosed(self)->int:
        """Return total minutes lot has been closed."""
        return self.minutes_closed

    def displayStatus(self):
        """Display lot name and status (% full | CLOSED)."""
        status = ""
        percent = self.getPercentFull()
        if percent >= self.CLOSED_THRESHOLD:
            status = "CLOSED"
        else:
            status = f"{percent:.1f}%"
        print(f"{self.name} parking lot status: {status}")
