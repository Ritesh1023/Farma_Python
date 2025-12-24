-- Add image column to addagroproducts table
-- Run this if you already ran database_updates.sql before

ALTER TABLE `addagroproducts` ADD COLUMN `image` VARCHAR(200) DEFAULT 'default.jpg' AFTER `price`;

-- If the column already exists, you can skip this or update existing records
-- UPDATE `addagroproducts` SET `image` = 'default.jpg' WHERE `image` IS NULL;
