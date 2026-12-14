[
  {
    $group: {
      _id: {
        hour: {
          $hour: "$tpep_pickup_datetime"
        }
      },
      total_trips: {
        $sum: 1
      },
      average_duration: {
        $avg: "$trip_duration_minutes"
      },
      minimum_duration: {
        $min: "$trip_duration_minutes"
      },
      maximum_duration: {
        $max: "$trip_duration_minutes"
      }
    }
  },
  {
    $sort: {
      "_id.hour": 1
    }
  },
  {
    $project: {
      _id: 0,
      hour: "$_id.hour",
      total_trips: 1,
      average_duration: {
        $round: ["$average_duration", 2]
      },
      minimum_duration: {
        $round: ["$minimum_duration", 2]
      },
      maximum_duration: {
        $round: ["$maximum_duration", 2]
      }
    }
  }
]