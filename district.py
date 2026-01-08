# 11/20/25

from parking_lot import ParkingLot

class District:
    """
    Manages parking lots within a district.
    """

    def __init__(self, name1: str, capacity1: int, name2: str, capacity2: int,
                       name3: str, capacity3: int):
        """
        Set up a district with three parking lots.
        @param name1 Name of the first parking lot
        @param capacity1 Maximum number of vehicles for the first parking lot
        @param name2 Name of the second parking lot
        @param capacity2 Maximum number of vehicles for the second parking lot
        @param name3 Name of the third parking lot
        @param capacity3 Maximum number of vehicles for the third parking lot
        """
        self.lot1 = ParkingLot(capacity1, name1)
        self.lot2 = ParkingLot(capacity2, name2)
        self.lot3 = ParkingLot(capacity3, name3)
        # adding attributes for tracking closed time
        self.last_timestamp = 0
        self.minutes_all_closed = 0
        self.all_closed = False


    def displayStatus(self):
        """
        Displays status information for all three lots.
        @see ParkingLot.displayStatus() for the format for each.
        """
        print("District status:")
        print("  ",end="")
        self.lot1.displayStatus()
        print("  ",end="")
        self.lot2.displayStatus()
        print("  ",end="")
        self.lot3.displayStatus()
        print()


    def getMinutesClosed(self)->int:
        """
        Returns the amount of time all three lots have been
        simultaneously closed.
        """
        return self.minutes_all_closed


    def getNumberOfSpotsRemaining(self)->int:
        """Returns the number of remaining parking spots in the district."""
        return (self.lot1.getNumberOfSpotsRemaining()
                + self.lot2.getNumberOfSpotsRemaining()
                + self.lot3.getNumberOfSpotsRemaining())

    
    def isClosed(self)->bool:
        """
        Checks the status of all three lots in the district and
        returns true if they are all closed and false otherwise.
        """
        return self.lot1.isClosed() and self.lot2.isClosed() and self.lot3.isClosed()
    
    
    def _updateClosedTime(self, timestamp: int):
        """Private helper tracks and updates minutes when all lots are closed."""
        # ignore if timestamp less than previous
        if timestamp < self.last_timestamp:
            return
        # if all closed, update minutes closed with the difference between given and last timestamp
        if self.all_closed:
            self.minutes_all_closed += timestamp - self.last_timestamp
        # update last timestamp
        self.last_timestamp = timestamp
        # evaluate and assign status (open | closed)
        self.all_closed = self.isClosed()
    

    def markVehicleEntry(self, lotNumber: int, timestamp: int):
        """
        Records a vehicle entering a lot at a specified timestamp.
        This calls ParkingLot.markVehicleEntry for the lot corresponding
        to lotNumber (e.g., if lotNumber==1, call markVehicleEntry on lot1).
        If lotNumber is out of range, the method should return without
        doing anything else.
        @param lotNumber Number of lot (should be 1, 2, or 3)
        @param timestamp Entry timestamp in minutes since all lots were opened.
        """
        # evaluate and update closed time, if all lots closed
        self._updateClosedTime(timestamp)
        if lotNumber == 1:
            self.lot1.markVehicleEntry(timestamp)
        elif lotNumber == 2:
            self.lot2.markVehicleEntry(timestamp)
        elif lotNumber == 3:
            self.lot3.markVehicleEntry(timestamp)
        else:
            return
        # evaluate and update all lot status (open | closed)
        self.all_closed = self.isClosed()


    def markVehicleExit(self, lotNumber: int, timestamp: int):
        """
        Records a vehicle exiting a lot at a specified timestamp.
        This calls ParkingLot.markVehicleExit for the lot corresponding
        to lotNumber (e.g., if lotNumber==1, call markVehicleExit on lot1).
        If lotNumber is out of range, the method should return without
        doing anything else.
        @param lotNumber Number of lot (should be 1, 2, or 3)
        @param timestamp Exit timestamp in minutes since all lots were opened.
        """
        # evaluate and update closed time, if all lots closed
        self._updateClosedTime(timestamp)
        if lotNumber == 1:
            self.lot1.markVehicleExit(timestamp)
        elif lotNumber == 2:
            self.lot2.markVehicleExit(timestamp)
        elif lotNumber == 3:
            self.lot3.markVehicleExit(timestamp)
        else:
            return
        # evaluate and update all lot status (open | closed)
        self.all_closed = self.isClosed()


##end of class District