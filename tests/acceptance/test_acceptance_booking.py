from drivers.booking_driver import BookingDriver


def test_scenario_1_given_20_seats_and_25yo_when_book_2_then_succeeds_18_left():
    # Given a movie has 20 seats and a customer is 25 years old
    driver = BookingDriver()
    driver.create_movie("Inception", 20)
    driver.create_customer("Jordan", 25)

    # When 2 tickets are booked
    driver.book_tickets(2)

    # Then booking succeeds and 18 seats remain available
    assert driver.booking_succeeded() is True
    assert driver.available_seats() == 18


def test_scenario_2_given_3_seats_and_13yo_when_book_3_then_succeeds_0_left():
    # Given a movie has 3 seats and a customer is 13 years old
    driver = BookingDriver()
    driver.create_movie("Arrival", 3)
    driver.create_customer("Sam", 13)

    # When 3 tickets are booked
    driver.book_tickets(3)

    # Then booking succeeds and 0 seats remain available
    assert driver.booking_succeeded() is True
    assert driver.available_seats() == 0


def test_scenario_3_given_15_seats_and_12yo_when_book_1_then_fails_15_left():
    # Given a movie has 15 seats and a customer is 12 years old
    driver = BookingDriver()
    driver.create_movie("The Matrix", 15)
    driver.create_customer("Leo", 12)

    # When 1 ticket is booked
    driver.book_tickets(1)

    # Then booking fails and 15 seats remain available
    assert driver.booking_succeeded() is False
    assert driver.available_seats() == 15


def test_scenario_4_given_10_seats_and_30yo_when_book_0_then_fails_10_left():
    # Given a movie has 10 seats and a customer is 30 years old
    driver = BookingDriver()
    driver.create_movie("Heat", 10)
    driver.create_customer("Priya", 30)

    # When 0 tickets are booked
    driver.book_tickets(0)

    # Then booking fails and 10 seats remain available
    assert driver.booking_succeeded() is False
    assert driver.available_seats() == 10


def test_scenario_5_given_4_seats_and_22yo_when_book_5_then_fails_4_left():
    # Given a movie has 4 seats and a customer is 22 years old
    driver = BookingDriver()
    driver.create_movie("Blade Runner", 4)
    driver.create_customer("Maya", 22)

    # When 5 tickets are booked
    driver.book_tickets(5)

    # Then booking fails and 4 seats remain available
    assert driver.booking_succeeded() is False
    assert driver.available_seats() == 4


def test_scenario_6_given_0_seats_and_28yo_when_book_1_then_fails_0_left():
    # Given a movie has 0 seats and a customer is 28 years old
    driver = BookingDriver()
    driver.create_movie("Dune", 0)
    driver.create_customer("Noah", 28)

    # When 1 ticket is booked
    driver.book_tickets(1)

    # Then booking fails and 0 seats remain available
    assert driver.booking_succeeded() is False
    assert driver.available_seats() == 0
