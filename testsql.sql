SELECT 
    h.code_name,
    h.rarity,
    j.total_skills
FROM hidden_attribute h
JOIN combat_attribute c ON h.code_name = c.codename
JOIN job_skills j ON c.id = j.id;