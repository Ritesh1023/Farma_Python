-- Add is_admin column to user table
ALTER TABLE `user` ADD COLUMN `is_admin` BOOLEAN DEFAULT FALSE AFTER `password`;

-- Add image column to addagroproducts table
ALTER TABLE `addagroproducts` ADD COLUMN `image` VARCHAR(200) DEFAULT 'default.jpg' AFTER `price`;

-- Create purchase table
CREATE TABLE IF NOT EXISTS `purchase` (
  `purchase_id` int(11) NOT NULL AUTO_INCREMENT,
  `product_id` int(11) NOT NULL,
  `product_name` varchar(100) NOT NULL,
  `buyer_name` varchar(50) NOT NULL,
  `buyer_email` varchar(50) NOT NULL,
  `buyer_phone` varchar(50) NOT NULL,
  `buyer_address` varchar(200) NOT NULL,
  `quantity` int(11) NOT NULL,
  `total_price` int(11) NOT NULL,
  `seller_email` varchar(50) NOT NULL,
  `status` varchar(50) DEFAULT 'Pending',
  `purchase_date` datetime DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`purchase_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Update an existing user to be admin (change email to your admin email)
-- UPDATE `user` SET `is_admin` = TRUE WHERE `email` = 'admin@example.com';
