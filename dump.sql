--
-- PostgreSQL database dump
--

-- Dumped from database version 15.4 (Debian 15.4-1.pgdg110+1)
-- Dumped by pg_dump version 15.4 (Debian 15.4-1.pgdg110+1)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Name: tiger; Type: SCHEMA; Schema: -; Owner: userdb
--

CREATE SCHEMA tiger;


ALTER SCHEMA tiger OWNER TO userdb;

--
-- Name: tiger_data; Type: SCHEMA; Schema: -; Owner: userdb
--

CREATE SCHEMA tiger_data;


ALTER SCHEMA tiger_data OWNER TO userdb;

--
-- Name: topology; Type: SCHEMA; Schema: -; Owner: userdb
--

CREATE SCHEMA topology;


ALTER SCHEMA topology OWNER TO userdb;

--
-- Name: SCHEMA topology; Type: COMMENT; Schema: -; Owner: userdb
--

COMMENT ON SCHEMA topology IS 'PostGIS Topology schema';


--
-- Name: fuzzystrmatch; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS fuzzystrmatch WITH SCHEMA public;


--
-- Name: EXTENSION fuzzystrmatch; Type: COMMENT; Schema: -; Owner: 
--

COMMENT ON EXTENSION fuzzystrmatch IS 'determine similarities and distance between strings';


--
-- Name: postgis; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS postgis WITH SCHEMA public;


--
-- Name: EXTENSION postgis; Type: COMMENT; Schema: -; Owner: 
--

COMMENT ON EXTENSION postgis IS 'PostGIS geometry and geography spatial types and functions';


--
-- Name: postgis_tiger_geocoder; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS postgis_tiger_geocoder WITH SCHEMA tiger;


--
-- Name: EXTENSION postgis_tiger_geocoder; Type: COMMENT; Schema: -; Owner: 
--

COMMENT ON EXTENSION postgis_tiger_geocoder IS 'PostGIS tiger geocoder and reverse geocoder';


--
-- Name: postgis_topology; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS postgis_topology WITH SCHEMA topology;


--
-- Name: EXTENSION postgis_topology; Type: COMMENT; Schema: -; Owner: 
--

COMMENT ON EXTENSION postgis_topology IS 'PostGIS topology spatial types and functions';


SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: activities; Type: TABLE; Schema: public; Owner: userdb
--

CREATE TABLE public.activities (
    id integer NOT NULL,
    name character varying(100) NOT NULL,
    parent_id integer
);


ALTER TABLE public.activities OWNER TO userdb;

--
-- Name: activities_id_seq; Type: SEQUENCE; Schema: public; Owner: userdb
--

CREATE SEQUENCE public.activities_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.activities_id_seq OWNER TO userdb;

--
-- Name: activities_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: userdb
--

ALTER SEQUENCE public.activities_id_seq OWNED BY public.activities.id;


--
-- Name: alembic_version; Type: TABLE; Schema: public; Owner: userdb
--

CREATE TABLE public.alembic_version (
    version_num character varying(32) NOT NULL
);


ALTER TABLE public.alembic_version OWNER TO userdb;

--
-- Name: buildings; Type: TABLE; Schema: public; Owner: userdb
--

CREATE TABLE public.buildings (
    id integer NOT NULL,
    address character varying(255) NOT NULL,
    location public.geography(Point,4326) NOT NULL
);


ALTER TABLE public.buildings OWNER TO userdb;

--
-- Name: buildings_id_seq; Type: SEQUENCE; Schema: public; Owner: userdb
--

CREATE SEQUENCE public.buildings_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.buildings_id_seq OWNER TO userdb;

--
-- Name: buildings_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: userdb
--

ALTER SEQUENCE public.buildings_id_seq OWNED BY public.buildings.id;


--
-- Name: organization_activities; Type: TABLE; Schema: public; Owner: userdb
--

CREATE TABLE public.organization_activities (
    organization_id integer NOT NULL,
    activity_id integer NOT NULL
);


ALTER TABLE public.organization_activities OWNER TO userdb;

--
-- Name: organizations; Type: TABLE; Schema: public; Owner: userdb
--

CREATE TABLE public.organizations (
    id integer NOT NULL,
    name character varying(255) NOT NULL,
    building_id integer NOT NULL
);


ALTER TABLE public.organizations OWNER TO userdb;

--
-- Name: organizations_id_seq; Type: SEQUENCE; Schema: public; Owner: userdb
--

CREATE SEQUENCE public.organizations_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.organizations_id_seq OWNER TO userdb;

--
-- Name: organizations_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: userdb
--

ALTER SEQUENCE public.organizations_id_seq OWNED BY public.organizations.id;


--
-- Name: phone_numbers; Type: TABLE; Schema: public; Owner: userdb
--

CREATE TABLE public.phone_numbers (
    id integer NOT NULL,
    number character varying(20) NOT NULL,
    organization_id integer NOT NULL
);


ALTER TABLE public.phone_numbers OWNER TO userdb;

--
-- Name: phone_numbers_id_seq; Type: SEQUENCE; Schema: public; Owner: userdb
--

CREATE SEQUENCE public.phone_numbers_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.phone_numbers_id_seq OWNER TO userdb;

--
-- Name: phone_numbers_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: userdb
--

ALTER SEQUENCE public.phone_numbers_id_seq OWNED BY public.phone_numbers.id;


--
-- Name: activities id; Type: DEFAULT; Schema: public; Owner: userdb
--

ALTER TABLE ONLY public.activities ALTER COLUMN id SET DEFAULT nextval('public.activities_id_seq'::regclass);


--
-- Name: buildings id; Type: DEFAULT; Schema: public; Owner: userdb
--

ALTER TABLE ONLY public.buildings ALTER COLUMN id SET DEFAULT nextval('public.buildings_id_seq'::regclass);


--
-- Name: organizations id; Type: DEFAULT; Schema: public; Owner: userdb
--

ALTER TABLE ONLY public.organizations ALTER COLUMN id SET DEFAULT nextval('public.organizations_id_seq'::regclass);


--
-- Name: phone_numbers id; Type: DEFAULT; Schema: public; Owner: userdb
--

ALTER TABLE ONLY public.phone_numbers ALTER COLUMN id SET DEFAULT nextval('public.phone_numbers_id_seq'::regclass);


--
-- Data for Name: activities; Type: TABLE DATA; Schema: public; Owner: userdb
--

COPY public.activities (id, name, parent_id) FROM stdin;
1	Еда	\N
2	Мясная продукция	1
3	Молочная продукция	1
5	Автомобили	\N
8	Новые легковые авто	7
9	Новые грузовые авто	6
12	Сервис и обслуживание легковых авто	7
13	Сервис и обслуживание грузовых авто	6
10	Запчасти и аксессуары для грузовых авто	6
11	Запчасти и аксессуары для легковых авто	7
6	Автомобили грузовые	5
7	Автомобили легковые	5
\.


--
-- Data for Name: alembic_version; Type: TABLE DATA; Schema: public; Owner: userdb
--

COPY public.alembic_version (version_num) FROM stdin;
d6c7fbc52e08
\.


--
-- Data for Name: buildings; Type: TABLE DATA; Schema: public; Owner: userdb
--

COPY public.buildings (id, address, location) FROM stdin;
7	ул. Пермская, 5с1	0101000020E610000062BB7B80EEDD4240C5724BAB21E94B40
12	ул. Пермская, 7с2	0101000020E6100000AEF199EC9FDD424033E202D028E94B40
8	бульвар Маршала Рокоссовского, 7к1	0101000020E6100000471E882CD2DC424071E2AB1DC5E74B40
14	ул. Богородский Вал, 6к2	0101000020E61000003F1EFAEE56DA4240AAB69BE09BE64B40
15	Колодезный переулок, 2А	0101000020E61000004B04AA7F10D94240B2F336363BE64B40
\.


--
-- Data for Name: organization_activities; Type: TABLE DATA; Schema: public; Owner: userdb
--

COPY public.organization_activities (organization_id, activity_id) FROM stdin;
4	1
4	2
5	1
5	3
6	2
7	9
7	10
7	13
8	11
8	12
9	8
9	11
9	12
\.


--
-- Data for Name: organizations; Type: TABLE DATA; Schema: public; Owner: userdb
--

COPY public.organizations (id, name, building_id) FROM stdin;
4	Русская мясная компания	7
5	Русская молочная компания	12
6	Мясной магазин	7
7	Автоцентр ГАЗ	8
8	Автосервис Василий и Ко	14
9	Лада-авто	15
\.


--
-- Data for Name: phone_numbers; Type: TABLE DATA; Schema: public; Owner: userdb
--

COPY public.phone_numbers (id, number, organization_id) FROM stdin;
5	+7 (495) 123-45-67	4
6	+7 (495) 345-45-12	4
7	+7 (495) 978-45-67	5
8	+7 (495) 765-45-12	5
9	+7-995-123-45-78	6
10	8 (800) 500-13-29	7
11	+7 (999) 150-15-28	8
12	8 (800) 777-88-99	9
\.


--
-- Data for Name: spatial_ref_sys; Type: TABLE DATA; Schema: public; Owner: userdb
--

COPY public.spatial_ref_sys (srid, auth_name, auth_srid, srtext, proj4text) FROM stdin;
\.


--
-- Data for Name: geocode_settings; Type: TABLE DATA; Schema: tiger; Owner: userdb
--

COPY tiger.geocode_settings (name, setting, unit, category, short_desc) FROM stdin;
\.


--
-- Data for Name: pagc_gaz; Type: TABLE DATA; Schema: tiger; Owner: userdb
--

COPY tiger.pagc_gaz (id, seq, word, stdword, token, is_custom) FROM stdin;
\.


--
-- Data for Name: pagc_lex; Type: TABLE DATA; Schema: tiger; Owner: userdb
--

COPY tiger.pagc_lex (id, seq, word, stdword, token, is_custom) FROM stdin;
\.


--
-- Data for Name: pagc_rules; Type: TABLE DATA; Schema: tiger; Owner: userdb
--

COPY tiger.pagc_rules (id, rule, is_custom) FROM stdin;
\.


--
-- Data for Name: topology; Type: TABLE DATA; Schema: topology; Owner: userdb
--

COPY topology.topology (id, name, srid, "precision", hasz) FROM stdin;
\.


--
-- Data for Name: layer; Type: TABLE DATA; Schema: topology; Owner: userdb
--

COPY topology.layer (topology_id, layer_id, schema_name, table_name, feature_column, feature_type, level, child_id) FROM stdin;
\.


--
-- Name: activities_id_seq; Type: SEQUENCE SET; Schema: public; Owner: userdb
--

SELECT pg_catalog.setval('public.activities_id_seq', 15, true);


--
-- Name: buildings_id_seq; Type: SEQUENCE SET; Schema: public; Owner: userdb
--

SELECT pg_catalog.setval('public.buildings_id_seq', 15, true);


--
-- Name: organizations_id_seq; Type: SEQUENCE SET; Schema: public; Owner: userdb
--

SELECT pg_catalog.setval('public.organizations_id_seq', 9, true);


--
-- Name: phone_numbers_id_seq; Type: SEQUENCE SET; Schema: public; Owner: userdb
--

SELECT pg_catalog.setval('public.phone_numbers_id_seq', 12, true);


--
-- Name: topology_id_seq; Type: SEQUENCE SET; Schema: topology; Owner: userdb
--

SELECT pg_catalog.setval('topology.topology_id_seq', 1, false);


--
-- Name: activities activities_pkey; Type: CONSTRAINT; Schema: public; Owner: userdb
--

ALTER TABLE ONLY public.activities
    ADD CONSTRAINT activities_pkey PRIMARY KEY (id);


--
-- Name: alembic_version alembic_version_pkc; Type: CONSTRAINT; Schema: public; Owner: userdb
--

ALTER TABLE ONLY public.alembic_version
    ADD CONSTRAINT alembic_version_pkc PRIMARY KEY (version_num);


--
-- Name: buildings buildings_pkey; Type: CONSTRAINT; Schema: public; Owner: userdb
--

ALTER TABLE ONLY public.buildings
    ADD CONSTRAINT buildings_pkey PRIMARY KEY (id);


--
-- Name: organization_activities organization_activities_pkey; Type: CONSTRAINT; Schema: public; Owner: userdb
--

ALTER TABLE ONLY public.organization_activities
    ADD CONSTRAINT organization_activities_pkey PRIMARY KEY (organization_id, activity_id);


--
-- Name: organizations organizations_pkey; Type: CONSTRAINT; Schema: public; Owner: userdb
--

ALTER TABLE ONLY public.organizations
    ADD CONSTRAINT organizations_pkey PRIMARY KEY (id);


--
-- Name: phone_numbers phone_numbers_pkey; Type: CONSTRAINT; Schema: public; Owner: userdb
--

ALTER TABLE ONLY public.phone_numbers
    ADD CONSTRAINT phone_numbers_pkey PRIMARY KEY (id);


--
-- Name: idx_buildings_location; Type: INDEX; Schema: public; Owner: userdb
--

CREATE INDEX idx_buildings_location ON public.buildings USING gist (location);


--
-- Name: activities activities_parent_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: userdb
--

ALTER TABLE ONLY public.activities
    ADD CONSTRAINT activities_parent_id_fkey FOREIGN KEY (parent_id) REFERENCES public.activities(id);


--
-- Name: organization_activities organization_activities_activity_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: userdb
--

ALTER TABLE ONLY public.organization_activities
    ADD CONSTRAINT organization_activities_activity_id_fkey FOREIGN KEY (activity_id) REFERENCES public.activities(id);


--
-- Name: organization_activities organization_activities_organization_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: userdb
--

ALTER TABLE ONLY public.organization_activities
    ADD CONSTRAINT organization_activities_organization_id_fkey FOREIGN KEY (organization_id) REFERENCES public.organizations(id);


--
-- Name: organizations organizations_building_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: userdb
--

ALTER TABLE ONLY public.organizations
    ADD CONSTRAINT organizations_building_id_fkey FOREIGN KEY (building_id) REFERENCES public.buildings(id);


--
-- Name: phone_numbers phone_numbers_organization_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: userdb
--

ALTER TABLE ONLY public.phone_numbers
    ADD CONSTRAINT phone_numbers_organization_id_fkey FOREIGN KEY (organization_id) REFERENCES public.organizations(id);


--
-- PostgreSQL database dump complete
--

