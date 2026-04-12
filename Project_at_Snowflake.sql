create database Hotel_Db;
create or replace file format ff_csv
  type = 'CSV'
  field_optionally_enclosed_by = '"'
  skip_header = 1
  null_if = ('null','NULL','')

-- stage 
create or replace stage stg_hotel_bookings
  file_format = ff_csv;

-- Even though you store the file in a stage, you still need a bronze layer because both serve completely different purposes in a data pipeline. A stage in Snowflake is only used to store raw files like CSV or JSON temporarily—it is not designed for efficient querying or structured analysis. On the other hand, a bronze table is where that raw data gets loaded into a structured, queryable format inside the database. This allows you to run SQL queries, inspect data, and build further transformations. In a proper data engineering workflow, the stage acts as the entry point for files, while the bronze layer acts as the first persistent storage of raw data. Keeping a bronze layer is important because it preserves the original data exactly as it came, which helps in debugging, reprocessing, and ensuring data reliability. Without it, you would lose the ability to trace back to the raw data if something goes wrong in later stages like cleaning (silver) or analytics (gold). Therefore, even if the file exists in a stage, the bronze layer is essential for building a robust and scalable data pipeline.

-- Bronze table
create  table bronze_hotel_booking (
   booking_id STRING,
   hotel_id STRING,
   hotel_city STRING,
   customer_id STRING,
   customer_name STRING,
   customer_email STRING,
   check_in_date string,
   check_out_date string,
   room_type string,
   num_guests string,
   total_amount string,
   currency string,
   booking_status string
);


-- The COPY INTO bronze_hotel_booking FROM @stg_hotel_bookings FILE_FORMAT = (FORMAT_NAME = FF_CSV) ON_ERROR = 'CONTINUE'; command in Snowflake is used to load data from a stage into a table in a structured way. Here, COPY INTO bronze_hotel_booking specifies the target table where the data will be inserted, which in your case is the bronze layer storing raw data. The FROM @stg_hotel_bookings part tells Snowflake to read data from a stage, and the @ symbol is important because it denotes that the source is a stage (a storage location for files) rather than a table or query. The FILE_FORMAT = (FORMAT_NAME = FF_CSV) instructs Snowflake on how to interpret the file, such as handling CSV structure, delimiters, headers, and null values based on the predefined file format. Finally, ON_ERROR = 'CONTINUE' ensures that if any rows contain errors (such as data type mismatches or malformed values), Snowflake will skip those rows and continue loading the rest of the data instead of failing the entire operation. Overall, this command is a critical step in the data pipeline, moving raw data from file storage (stage) into a queryable table (bronze layer) while maintaining flexibility and fault tolerance during ingestion.

copy into bronze_hotel_booking from @stg_hotel_bookings
file_format = (FORMAT_NAME = FF_CSV) on_error = 'CONTINUE';

select  * from bronze_hotel_booking limit 50;

LIST @stg_hotel_bookings;

create table silver_hotel_bookings (
   booking_id varchar,
   hotel_id varchar,
   hotel_city varchar,
   customer_id varchar,
   customer_name varchar,
   customer_email varchar,
   check_in_date date,
   check_out_date date,
   room_type varchar,
   num_guests integer,
   total_amount float,
   currency varchar,
   booking_status varchar
);
-- 👉 You created silver_hotel_bookings to:  Clean, standardize, and structure the raw (bronze) data into usable format

select customer_email from BRONZE_HOTEL_BOOKING where not ( customer_email like '%@%.%') or customer_email is null;

select total_amount from BRONZE_HOTEL_BOOKING where try_to_number ( total_amount) < 0;
-- try_to_number : “Try to convert a value into a number — if it fails, return NULL instead of error”

select check_in_date , check_in_date from BRONZE_HOTEL_BOOKING where try_to_date ( check_out_date) < try_to_date(check_in_date);

select distinct booking_status from BRONZE_HOTEL_BOOKING;

insert into silver_hotel_bookings select booking_id , hotel_id , initcap(trim(hotel_city)) as hotel_city , customer_id ,
initcap(trim(customer_name)) as customer_name, 
  case 
    when customer_email like '%@%.%' then lower (trim(customer_email)) else null 
  end as customer_email , 
  try_to_date(nullif(check_in_date , '')) as check_in_date ,
  try_to_date(nullif(check_out_date , '')) as check_out_date,
  room_type,
  num_guests,
  abs(try_to_number(total_amount)) as total_amount , currency , 
  case 
    when lower(booking_status) in ('confirmeeed' , 'confirmd') then 'Confirmed'
    else booking_status
  end as booking_status
  from BRONZE_HOTEL_BOOKING
  where 
    try_to_date(check_in_date) is not null 
    and try_to_date(check_out_date) is not null 
    and try_to_date(check_out_date) >= try_to_date(check_in_date) ;

select * from silver_hotel_bookings;    

create table gold_agg_daily_booking as select check_in_date as date , count(*) as total_booking , sum(total_amount) as total_revenue
from silver_hotel_bookings group by check_in_date order by date;

create table gold_agg_hotel_city_sales as select hotel_city, sum( total_amount) as total_revenue from silver_hotel_bookings
group by hotel_city order by total_revenue desc;

create table gold_booking_clean as select 
   booking_id 
   hotel_id ,
   hotel_city ,
   customer_id ,
   customer_name ,
   customer_email ,
   check_in_date ,
   check_out_date ,
   room_type ,
   num_guests ,
   total_amount ,
   currency ,
   booking_status 

   from silver_hotel_bookings ;

   select * from gold_agg_daily_booking;
   select * from gold_agg_hotel_city_sales;
   
