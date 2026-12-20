-- Synthetic demonstration tenant only; safe to discard. No real student records.
INSERT INTO institutions(id,name,domain) VALUES('11111111-1111-4111-8111-111111111111','AISSMS Institute of Information Technology · DEMO',NULL) ON CONFLICT(id) DO NOTHING;
INSERT INTO clubs(id,institution_id,name,verified_at,verification_method) VALUES('22222222-2222-4222-8222-222222222222','11111111-1111-4111-8111-111111111111','AISSMS Tech Club · DEMO',NULL,'demo seed; not verified') ON CONFLICT(id) DO NOTHING;
-- Deliberately no user, attendee, order, payment or restaurant commitment seed.
