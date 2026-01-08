from parking_lot import ParkingLot
from district import District


def main():
    """Main test method: calls other tests."""
    # Testing ParkingLot class
    testSmallLot()
    testOverfillingLot()
    testParkingLot()
    testComingAndGoing()
    # Testing District class
    testTinyDistrict()
    testDistrict()
    testHeavyUsage()
    displayMessage("All tests finished.")
## end of main()


def displayError(message: str):
    """
    Display message to the console
    @param message error message to be displayed
    """
    print(">>> Error: " + message)


def displayMessage(message: str):
    """
    Display message to the console
    @param message message to be displayed
    """
    print(">" + message)


def testSmallLot():
    """Simple test of one parking lot to verify basic functionality."""
    displayMessage("Testing Small Lot...")
    driveway = ParkingLot(1, "Blacktop")
    if(not driveway.getName()=="Blacktop"):
        displayError("ParkingLot.getName() not working, expected 'Blacktop'"
                    +" not '"+ driveway.getName() + "'.")
    if(abs(ParkingLot.CLOSED_THRESHOLD-80)>0.01):
        displayError("Incorrect threshold for closed lot.")
    if(driveway.isClosed()):
        displayError("Empty driveway is closed.")
    driveway.markVehicleEntry(5)
    if(not driveway.isClosed()):
        displayError("Driveway with something in it is not closed.")
    driveway.displayStatus()
    driveway.markVehicleExit(400)
    if(driveway.getNumberOfSpotsRemaining()!=1):
        displayError("Empty driveway should have no vehicles in it.")
    if(driveway.getMinutesClosed()!=395):
        displayError("Wrong number of minutes while sleeping overnight.")
        print(driveway.getMinutesClosed())
    displayMessage("Finished Testing Small Lot\n")
##end of testSmallLot()


def testOverfillingLot():
    """
    Test some boundary conditions on lot closure including what happens
    if a vehicle enters when the lot is marked as being closed.
    """
    displayMessage("Testing Overfilling a Lot...")
    driveway = ParkingLot(9, "Blacktop")
    for i in range(7):
        driveway.markVehicleEntry(2)
    driveway.markVehicleEntry(3)
    if(not driveway.isClosed()):
        displayError("Expected 9-vehicle driveway to be closed at timestamp 3.")
    driveway.markVehicleExit(12)
    if(driveway.isClosed()):
        displayError("Expected 9-vehicle driveway to be open at timestamp 12.")
    if(driveway.getMinutesClosed()!=9):
        displayError("9-vehicle driveway test should have 9 minutes closed but you have " + str(driveway.getMinutesClosed()) + ".")
    driveway = ParkingLot(10)
    for i in range(7):
        driveway.markVehicleEntry(2)
    driveway.markVehicleEntry(3) ## 8 cars in, now closed
    if(not driveway.isClosed()):
        displayError("Expected 10-vehicle driveway to be closed at timestamp 3.")
    driveway.markVehicleExit(12) ## now 7 cars in, no longer closed
    if(driveway.isClosed()):
        displayError("Expected 10-vehicle driveway to be open at timestamp 12.")
    driveway.markVehicleEntry(13); ## 8 cars in, now closed
    driveway.markVehicleExit(15); ## now 7 cars in, no longer closed
    if(driveway.getMinutesClosed()!=11):
        displayError("10-vehicle driveway test should have 11 closed minutes but you have " + str(driveway.getMinutesClosed()) + ".")
    pad = ParkingLot(9, "White")
    for i in range(7):
        pad.markVehicleEntry(2)
    pad.markVehicleEntry(3) ##now 8 vehicles in, therefore closed since 8/9>=0.8
    if(not pad.isClosed()):
        displayError("Expected pad to be closed at timestamp 3.")
    pad.markVehicleEntry(4) ## now 9 vehicles in
    if(pad.getNumberOfSpotsRemaining()!=0):
        displayError("Expected 0 spots remaining on pad at timestamp 4.")
    pad.markVehicleExit(11) ## 8 cars in
    pad.markVehicleExit(12) ## 7 cars in, no longer closed
    if(pad.isClosed()):
        displayError("Expected pad to be open at timestamp 12.")
    if(pad.getMinutesClosed()!=9):
        displayError("Test with over-full lot should have 9 minutes closed but you have " + str(pad.getMinutesClosed()) + ".")
    displayMessage("Finished Testing Overfilling a Lot\n")
##end of testOverfillingLot()


def testParkingLot():
    """
    Uses other functions to test the ParkingLot class.
    Creates a lot with four spaces that is used for most of the tests.
    """
    displayMessage("More Complete Test of Parking Lot...")
    lot = ParkingLot(4)
    if(lot.getName() != "test"):
        displayError("Lot name should be 'test' not '" + lot.getName() + "'.")
    testFillingLot(lot)
    testRefillingLot(lot)
    testEmptyingLot(lot)
    test0TimeEntryExit()
    testFillingTo80Percent()
    displayMessage("Finished More Complete Test of Parking Lot\n")
##end of testParkingLot()


def testComingAndGoing():
    """Test what happens when lot fills, empties, then refills."""
    displayMessage("Testing Coming and Going...")
    busy = ParkingLot(5)
    busy.markVehicleEntry(5)
    busy.markVehicleEntry(10)
    busy.markVehicleEntry(12)
    if(busy.isClosed()):
        displayError("Busy lot should not be closed at timestamp 12.")
    busy.markVehicleEntry(15)
    if(not busy.isClosed()):
        displayError("Busy lot should be closed at timestamp 15.")
    if(busy.getNumberOfSpotsRemaining()!=1):
        displayError("Busy lot should have 1 spot open at timestamp 15.")
    busy.markVehicleEntry(20)
    if(busy.getNumberOfSpotsRemaining()!=0):
        displayError("Busy lot should have 0 spots open at timestamp 20.")
    busy.markVehicleExit(23)
    if(busy.getNumberOfSpotsRemaining()!=1):
        displayError("Busy lot should have 1 spot open at timestamp 23.")
    busy.markVehicleExit(25)
    busy.markVehicleExit(25)
    if(busy.getMinutesClosed()!=10):
        displayError("Busy parking lot should have been closed for 10 minutes at timestamp 30.")
    busy.markVehicleEntry(33)
    busy.markVehicleEntry(35)
    if(not busy.isClosed()):
        displayError("Busy lot should be closed at timestamp 35.")
    if(busy.getNumberOfSpotsRemaining()!=1):
        displayError("Busy lot should have 1 spot open at timestamp 35.")
    busy.markVehicleEntry(40)
    if(busy.getNumberOfSpotsRemaining()!=0):
        displayError("Busy lot should have 0 spots open at timestamp 40.")
    busy.markVehicleExit(45)
    if(busy.getNumberOfSpotsRemaining()!=1):
        displayError("Busy lot should have 1 spot open at timestamp 45.")
    busy.markVehicleExit(50)
    busy.markVehicleExit(54)
    busy.markVehicleExit(60)
    busy.markVehicleExit(60)
    if(busy.getMinutesClosed()!=25):
        displayError("Busy parking lot should have been closed for 25 minutes.")
    if(busy.getNumberOfSpotsRemaining()!=5): ##5 spots remaining means empty
        displayError("Busy lot should be empty at end.")
    displayMessage("Finished Testing Coming and Going\n")


def testTinyDistrict():
    """
    Create district with small parking lots, fill them, then
    ensure one is not closed.
    """
    displayMessage("Testing Tiny District...")
    ourTown = District("Red", 1, "Green", 1, "Blue", 2)
    ourTown.markVehicleEntry(2, 5)
    ourTown.markVehicleEntry(1, 7)
    ourTown.markVehicleEntry(3, 10)
    ourTown.markVehicleEntry(3, 12)
    if(not ourTown.isClosed()):
        displayError("The tiny district should be closed at timestamp 12.")
    if(ourTown.getNumberOfSpotsRemaining()!=0):
        displayError("Expected 0 spots remaining in district (not "
                     +str(ourTown.getNumberOfSpotsRemaining()) + ").")
    ourTown.markVehicleExit(2, 15)
    if(ourTown.isClosed()):
        displayError("Tiny district should be open at timestamp 15.")
    if(ourTown.getNumberOfSpotsRemaining()!=1):
        displayError("Expected 1 spot remaining in district (not "
                     +str(ourTown.getNumberOfSpotsRemaining()) + ").")
    ourTown.displayStatus()
    ourTown.markVehicleExit(1, 17)
    ourTown.markVehicleEntry(2, 18)
    if(ourTown.isClosed()):
        displayError("Tiny district should be open at timestamp 18.")
    displayMessage("Lots were closed for " + str(ourTown.getMinutesClosed())
                  +" min. in tiny district.")
    if(ourTown.getMinutesClosed()!=3):
        displayError("Tiny district should have been closed for 3 minutes.")
    displayMessage("Finished Testing Tiny District\n")
##end of testTinyDistrict()


def testDistrict():
    displayMessage("Testing Normal District...")
    airport = District("Brown", 10, "Green", 15, "Black", 12)
    for i in range(7):
        airport.markVehicleEntry(1, i)
        airport.markVehicleEntry(2, i)
        airport.markVehicleEntry(2, i)
        airport.markVehicleEntry(3, i)
        if(airport.isClosed()):
            displayError("Airport closed at timestamp 7.")
    if(airport.getNumberOfSpotsRemaining()!=9):
        displayError("Expected 9 spots remaining in district (not "
                + str(airport.getNumberOfSpotsRemaining()) + ").")
    displayMessage("Airport at timestamp 7:")
    airport.displayStatus()

    airport.markVehicleEntry(1, 8)
    if(airport.isClosed()):
        displayError("Airport closed at timestamp 8.")
    displayMessage("Airport at timestamp 8:")
    airport.displayStatus()

    airport.markVehicleEntry(3, 9)
    airport.markVehicleEntry(3, 10)
    airport.markVehicleEntry(3, 10)
    if(not airport.isClosed()):
        displayError("Airport not closed at timestamp 10.")
    displayMessage("Airport at timestamp 10:")
    airport.displayStatus()
    displayMessage("Finished Testing Normal District\n")
##end of testDistrict()


def testHeavyUsage():
    displayMessage("Testing Heavily Used District...")
    town = District("Pink", 25, "Blue", 30, "Gray", 10)
    usage = ( "111243432523124321322156421123666324121345534534221" +
            ## fill up lots
            "1111111122111122221111211122222233222222" +
            ## a period of constant in/out traffic
            "4141414141525252525252636363636363636363636363636363636414141" +
            ## a number of vehicles leave
            "55556556655454645546454446" +
            ## random behavior at the end of the period
            "113232312434524621525241255146254245654241422211122661212321232")
    minute = 60  ## no activity until an hour into the day
    for cmd in usage:
        if(cmd == 's'):
            town.displayStatus()
        elif(cmd<='3'):
            town.markVehicleEntry(ord(cmd)-ord('0'), minute)
        else:
            town.markVehicleExit(ord(cmd)-ord('3'), minute)
        minute+=1
    displayMessage("At end of day, all lots closed " 
                 + str(town.getMinutesClosed()) + " min.")
    town.displayStatus()
    displayMessage("Finished Testing Heavily Used District\n")
## end of testHeavyUsage()



def testFillingLot(lot: ParkingLot):
    """
    Tests adding three vehicles to a lot with four spaces. Vehicles enter
    at timestamp 10, 12, and 13, the status is checked. Another vehicle
    enters at timestamp 20 and the status is checked again. One vehicle
    then leaves followed by a final status check.
    @param lot A parking lot with four spaces
    """
    displayMessage("Testing ParkingLot")
    lot.markVehicleEntry(10)
    lot.markVehicleEntry(12)
    lot.markVehicleEntry(13)
    lot.displayStatus()
    if(lot.isClosed()):
        displayError("Lot closed with just 3 vehicles.")
    if(lot.getMinutesClosed()!=0):
        displayError("Closed minutes should be 0.")
    lot.markVehicleEntry(20)
    lot.displayStatus()
    if(not lot.isClosed()):
        displayError("Lot not closed with 4 vehicles.")
    lot.markVehicleExit(31)
    if(lot.isClosed()):
        displayError("Lot closed after first exit.")
    if(lot.getMinutesClosed()!=11):
        displayError("Expected 11 minutes of closed time, got "
                    + str(lot.getMinutesClosed()) + ".")
##end of testFillingLot()



def testRefillingLot(lot: ParkingLot):
    """
    This continues the test started in testFillingLot and assumes
    initially there are three vehicles in the lot. One leaves and
    two more enter. A vehicle leaves at 57 minutes, and the status
    is rechecked. Finally, the parking lot is returned to closed at 71
    minutes.
    
    @param lot A parking lot with four spaces; must be same lot passed to testFillingLot()
    """
    if(lot.getNumberOfSpotsRemaining()!=1):
        displayError("Expected 1 spot remaining in lot.")
    lot.markVehicleExit(45)
    ## lot has 2 vehicles
    lot.displayStatus()
    lot.markVehicleEntry(50)
    lot.markVehicleEntry(52)
    lot.markVehicleExit(57)  ## add 5 minutes
    ## returned to 3 vehicles
    if(lot.getNumberOfSpotsRemaining()!=1):
        displayError("Expected 1 spot remaining in lot.")
    lot.markVehicleEntry(71)
    if(not lot.isClosed()):
        displayError("Expected closed lot at 71 minutes.")
##end of testRefillingLot()


def testEmptyingLot(lot: ParkingLot):
    """
    This continues the test started in testRefillingLot and assumes
    all four spaces are filled. A vehicle leaves at 79 minutes,
    followed by vehicles at 91, 92, and 94. The status is checked to
    make sure no vehicles are on the lot.

    @param lot A parking lot with four spaces; must be same lot passed to testReFillingLot()
    """
    if(lot.getNumberOfSpotsRemaining()!=0):
        displayError("Expected 0 spots remaining in lot.")
    lot.markVehicleExit(79)   ## add 8 minutes
    if(lot.getMinutesClosed()!=24):
        displayError("Expected 24 minutes of closed time, got "
                    + str(lot.getMinutesClosed()) + ".")
    if(lot.isClosed()):
        displayError("Expected non-closed lot at 79 minutes.")
    lot.markVehicleExit(91)
    lot.markVehicleExit(92)
    lot.markVehicleExit(94)
    lot.displayStatus()
    if(lot.getNumberOfSpotsRemaining()!=4):
        displayError("Lot should be empty at 94 minutes.")
    if(lot.getMinutesClosed()!=24):
        displayError("Expected 24 minutes of closed time at end.")
##end of testEmptyingLot()


def test0TimeEntryExit():
    """
    Test entry/exit where the timestamp is in the past, and that entering
    and exiting within the same minute works.
    """
    lot = ParkingLot(6)

    lot.markVehicleEntry(50)
    if(lot.getNumberOfSpotsRemaining()!=5):
        displayError("Expected 5 (not " + str(lot.getNumberOfSpotsRemaining())
                   + ") spots remaining in lot at timestamp 50.")
    ## try to enter, exit in past
    lot.markVehicleEntry(49)
    if(lot.getNumberOfSpotsRemaining()!=5):
        displayError("Expected 5 (not " + str(lot.getNumberOfSpotsRemaining())
                   + ") spots remaining in lot at timestamp in the past.")
    lot.markVehicleExit(49)
    if(lot.getNumberOfSpotsRemaining()!=5):
        displayError("Expected 5 (not " + str(lot.getNumberOfSpotsRemaining())
                  + ") spots remaining in lot at second timestamp in the past.")
    ## enter, exit all at once
    lot.markVehicleEntry(51)
    lot.markVehicleEntry(51)
    lot.markVehicleEntry(51)
    if(lot.getNumberOfSpotsRemaining()!=2):
        displayError("Expected 2 (not " + str(lot.getNumberOfSpotsRemaining())
                   + ") spots remaining in lot at timestamp 51.")
    if(lot.isClosed()):
        displayError("Lot should not be closed at timestamp 51.")
    lot.markVehicleEntry(51)
    if(lot.getNumberOfSpotsRemaining()!=1):
        displayError("Expected 1 (not " + str(lot.getNumberOfSpotsRemaining())
                + ") spots remaining in lot for second entry at timestamp 51.")
    if(not lot.isClosed()):
        displayError("Lot should be closed for second entry at 51.")
    lot.markVehicleExit(51)
    if(lot.getNumberOfSpotsRemaining()!=2):
        displayError("Expected 2 (not " + str(lot.getNumberOfSpotsRemaining())
                + ") spots remaining in lot after exit at timestamp 51.")
    if(lot.getMinutesClosed()!=0):
        displayError("Expecting 0 minutes closed after exit at timestamp 51.")
##end of test0TimeEntryExit()


def testFillingTo80Percent():
    """
     * Test putting 16 vehicles into a lot with 19 spaces. This is 84%,
     * just enough to be above the threshold. For the first check,
     * 15 vehicles are added and the test confirms the lot is not closed.
     * One more is added and the fact it is filled is confirmed. Then
     * all vehicles are removed and the system checks that the lot is
     * empty and that there was just one minute where it was closed.
    """
    lot = ParkingLot(19)
    for i in range(15):
        lot.markVehicleEntry(i)
    if(lot.getNumberOfSpotsRemaining()!=4):
        displayError("Expected 4 (not " + str(lot.getNumberOfSpotsRemaining())
                   + ") spots remaining in lot.")
    if(lot.getMinutesClosed()!=0):
        displayError("Expected 0 minutes of closed time at 15.")
    if(lot.isClosed()):
        displayError("Expected non-closed lot at 15 minutes.")
    lot.markVehicleEntry(16)
    if(not lot.isClosed()):
        displayError("Expected closed lot at 16 minutes.")
    lot.markVehicleExit(17)
    if(lot.isClosed()):
        displayError("Expected non-closed lot at 17 minutes.")
    for i in range(15):
        lot.markVehicleExit(i+17)
    if(lot.getNumberOfSpotsRemaining()!=19):
        displayError("Expected 19 (not " + str(lot.getNumberOfSpotsRemaining())
                   + ") spots remaining in lot.")
    if(lot.isClosed()):
        displayError("Expected non-closed lot after all left.")
    if(lot.getMinutesClosed()!=1):
        displayError("Lot was closed 1 minute.")
## end of testFillingTo80Percent()


#Start the execution here:
if __name__ == '__main__':
  main()