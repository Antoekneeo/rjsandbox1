DROP TABLE IF EXISTS cookies;

CREATE TABLE cookies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    cookie_type TEXT NOT NULL,
    short_description TEXT NOT NULL,
    long_description TEXT,
    ingredients_text TEXT,
    directions_text TEXT,
    image_path TEXT,
    image_alt TEXT,
    prep_time TEXT,
    cook_time TEXT,
    difficulty TEXT,
    yield_amount TEXT,
    dietary_info TEXT,
    storage_instructions TEXT
);

-- Sample cookie recipes
INSERT INTO cookies (name, cookie_type, short_description, long_description, ingredients_text, directions_text, image_path, image_alt, prep_time, cook_time, difficulty, yield_amount, dietary_info, storage_instructions) 
VALUES (
    'Classic Chocolate Chip',
    'Drop Cookie',
    'The all-time favorite soft and chewy chocolate chip cookies.',
    'This classic recipe yields perfectly golden, soft-centered cookies with crispy edges and melty chocolate chips throughout.',
    '2 1/4 cups all-purpose flour\n1 tsp baking soda\n1 tsp salt\n1 cup (2 sticks) unsalted butter, softened\n3/4 cup granulated sugar\n3/4 cup packed brown sugar\n1 tsp vanilla extract\n2 large eggs\n2 cups semi-sweet chocolate chips',
    '1. Preheat oven to 375°F (190°C).\n2. In small bowl, mix flour, baking soda and salt.\n3. In large bowl, beat butter, sugars, and vanilla until creamy.\n4. Add eggs one at a time, beating well.\n5. Gradually beat in flour mixture.\n6. Stir in chocolate chips.\n7. Drop by rounded tablespoon onto ungreased baking sheets.\n8. Bake 9-11 minutes or until golden brown.\n9. Cool on baking sheets 2 minutes; remove to wire racks.',
    'images/chocolate-chip.jpg',
    'Classic chocolate chip cookies on a cooling rack',
    '20 min',
    '10 min',
    'Easy',
    '4 dozen',
    'Contains: Wheat, Eggs, Dairy',
    'Store in an airtight container at room temperature for up to 1 week or freeze for up to 3 months.'
);
