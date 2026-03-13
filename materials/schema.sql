CREATE DATABASE IF NOT EXISTS theatre_tk
DEFAULT CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE theatre_tk;

CREATE TABLE IF NOT EXISTS ticket (
    ticket_id INT AUTO_INCREMENT PRIMARY KEY,
    price INT NOT NULL,
    play VARCHAR(50) NOT NULL
);

CREATE TABLE IF NOT EXISTS accounts (
    account_id INT AUTO_INCREMENT PRIMARY KEY,
    account_name VARCHAR(50),
    phone_number INT NOT NULL,
    account_level UNSIGNED DEFAULT 1
);

CREATE TABLE IF NOT EXISTS venue (
    venue_id INT PRIMARY KEY,
    size INT NOT NULL,
    sec_count INT NOT NULL,
    seat_count INT NOT NULL
);

CREATE TABLE IF NOT EXISTS play (
    play_id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(50) NOT NULL,
    poster VARCHAR(100) NOT NULL,
    staff VARCHAR(50),
    sponsor VARCHAR(50),
    start_d DATE NOT NULL,
    end_d DATE NOT NULL
);

CREATE TABLE IF NOT EXISTS order (
    order_time TIME,
    order_status BOOLEAN,
    PRIMARY KEY (ticket_id,order_id),
    FOREIGN KEY (ticket_id) REFERENCES ticket(ticket_id),
    FOREIGN KEY (order_id) REFERENCES order(order_id)
);

CREATE TABLE IF NOT EXISTS seat (
    seat_section INT NOT NULL,
    seat_status INT NOT NULL,
    seat_row INT NOT NULL,
    seat_seat INT NOT NULL,
    PRIMARY KEY (ticket_id,venue_id),
    FOREIGN KEY (ticket_id) REFERENCES ticket(ticket_id),
    FOREIGN KEY (venue_id) REFERENCES venue(venue_id)
);

CREATE TABLE IF NOT EXISTS schedule (
    start_time TIMESTAMP,
    end_time TIMESTAMP,
    PRIMARY KEY (venue_id,play_id),
    FOREIGN KEY (venue_id) REFERENCES venue(venue_id),
    FOREIGN KEY (play_id) REFERENCES play(play_id)
);