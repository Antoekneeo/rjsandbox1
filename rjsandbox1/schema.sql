CREATE TABLE IF NOT EXISTS cookies (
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

INSERT INTO cookies (
    name, cookie_type, short_description, long_description,
    ingredients_text, directions_text, image_path, image_alt,
    prep_time, cook_time, difficulty, yield_amount, dietary_info, storage_instructions
)
VALUES
    (
        'Classic Chocolate Chip',
        'Drop Cookie',
        'The all-time favorite soft and chewy chocolate chip cookies.',
        'This classic recipe yields perfectly golden, soft-centered cookies with crispy edges and melty chocolate chips throughout.',
        '2 1/4 cups all-purpose flour\n1 tsp baking soda\n1 tsp salt\n1 cup (2 sticks) unsalted butter, softened\n3/4 cup granulated sugar\n3/4 cup packed brown sugar\n1 tsp vanilla extract\n2 large eggs\n2 cups semi-sweet chocolate chips',
        'Preheat oven to 375°F (190°C).\nIn small bowl, mix flour, baking soda and salt.\nIn large bowl, beat butter, sugars, and vanilla until creamy.\nAdd eggs one at a time, beating well.\nGradually beat in flour mixture. Stir in chocolate chips.\nDrop by rounded tablespoon onto ungreased baking sheets.\nBake 9-11 minutes or until golden brown.\nCool on baking sheets 2 minutes; remove to wire racks to cool completely.',
        'images/about.webp',
        'Classic chocolate chip cookies on a cooling rack',
        '15 min',
        '10 min',
        'Easy',
        '4 dozen',
        'Contains: Wheat, Eggs, Dairy',
        'Store in an airtight container at room temperature for up to 1 week or freeze for up to 3 months.'
    ),
    (
        'Oatmeal Raisin',
        'Drop Cookie',
        'Hearty and wholesome oatmeal cookies packed with plump raisins.',
        'These comforting cookies are soft, chewy, and full of warm cinnamon flavor with sweet bursts of raisin in every bite.',
        '1 cup (2 sticks) unsalted butter, softened\n1 cup packed brown sugar\n1/2 cup granulated sugar\n2 large eggs\n2 tsp vanilla extract\n1 1/2 cups all-purpose flour\n1 tsp baking soda\n1 tsp ground cinnamon\n1/2 tsp salt\n3 cups old-fashioned oats\n1 1/2 cups raisins',
        'Preheat oven to 350°F (175°C).\nIn large bowl, beat butter and sugars until creamy.\nAdd eggs and vanilla; beat well.\nIn separate bowl, combine flour, baking soda, cinnamon and salt.\nGradually add to butter mixture, mixing well.\nStir in oats and raisins.\nDrop by rounded tablespoon onto ungreased cookie sheets.\nBake 10-12 minutes or until golden brown.\nCool 1 minute on cookie sheets; remove to wire rack.',
        'images/about.webp',
        'Oatmeal raisin cookies on a cooling rack',
        '15 min',
        '12 min',
        'Easy',
        '4 dozen',
        'Contains: Wheat, Eggs, Dairy',
        'Store in an airtight container at room temperature for up to 1 week or freeze for up to 2 months.'
    ),
        'Crispy fried spring rolls filled with savoury pork and vegetables.',
        'Lumpia are crisp Filipino spring rolls packed with seasoned meat and vegetables, perfect as appetisers or party snacks.',
        '1 lb ground pork\n1 cup shredded carrots\n1/2 cup chopped onions\n1 cup finely chopped cabbage\n2 cloves garlic, minced\n1 package lumpia wrappers\nSalt and pepper to taste\nOil for frying',
        'Combine pork, vegetables, and garlic; season with salt and pepper.\nPlace 2 tablespoons of filling on a wrapper, fold sides, and roll tightly.\nFry in hot oil until golden brown, about 3-5 minutes.\nDrain on paper towels and serve with sweet and sour sauce.',
        'images/lumpia.jpg',
        'Plate of golden fried lumpia with dipping sauce',
        '30 min',
        '15 min',
        'Medium'
    );
