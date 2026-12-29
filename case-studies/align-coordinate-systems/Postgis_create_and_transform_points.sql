--SELECT current_database();
--CREATE EXTENSION IF NOT EXISTS postgis;
--SELECT PostGIS_Version();
--SELECT ST_MakePoint(-63.58, 44.65);
--SELECT ST_AsText(ST_MakePoint(-63.58, 44.65));
--SELECT ST_AsText(
--    ST_MakePoint(-63.58, 44.65), 4326
--)；
--SELECT ST_SRID(
    ST_SetSRID(ST_MakePoint(-63.58, 44.65), 4326)
--);
--SELECT ST_AsText(
--    ST_Transform(
--        ST_SetSRID(
--            ST_MakePoint(-63.58, 44.65),
--            4326
--        ),
        32620
--    )
--);


CREATE TABLE public.cogs_day9_stop (
    id INTEGER PRIMARY KEY,
    name TEXT,
    geom GEOMETRY(Point, 4326)
);
INSERT INTO public.cogs_day9_stop
VALUES (
    120,
    'Main Street',
    ST_SetSRID(ST_MakePoint(-63.58, 44.65), 4326)
);
SELECT
    id,
    name,
    ST_AsText(geom),
    ST_SRID(geom)
FROM public.cogs_day9_stop;
SELECT
    id,
    name,
    ST_Transform(geom, 32620) AS geom
FROM public.cogs_day9_stop;