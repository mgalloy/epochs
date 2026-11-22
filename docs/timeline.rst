========
Timeline
========

special "timeline" item

All items in the timeline have a type:

- ``type`` -- one of the types described below: "timeline", "interval", "band",
  "line", "event", "numbering", "value", or "plot"

There are other common fields with the same format for allowable values:

- date fields -- dates are specified as anything ``dateutil.parser.parse``
  (`docs`_) can parse, also allows "now" to specify the current date/time
- ``duration`` -- specified as "X unit" where "X" must be an integer value and
  "unit" must be one of "second", "minute", "hour", "day", "week", "month",
  "year", or plural version of one of these, e.g., "3 days", "1 minute", or
  "5 year"
- color fields -- such as ``color``, ``title_color``, ``note_color``, can be
  specified the string values from `matplotlib colors`_ or sany of the names
  specified in `matplotlib color names`_

.. _docs: https://dateutil.readthedocs.io/en/stable/parser.html#dateutil.parser.parse
.. _matplotlib colors: https://matplotlib.org/stable/users/explain/colors/colors.html
.. _matplotlib color names: https://matplotlib.org/stable/gallery/color/named_colors.html


Timelines
=========

There can be only one "timeline" type item in a timeline. It defines the
coordinate system for the other items to be place on.

- ``start``
- ``end``
- ``width``
- ``height``
- ``top-margin``
- ``right-margin``
- ``bottom-margin``
- ``left-margin``
- ``axes``
- ``time_tick_display_cadence``
- ``title_fontsize``
- ``note_fontsize``
- ``tick-format``
- ``ticks`` -- "hours", "days", "weeks", "months", or "years"


Intervals
=========

Intervals are represented by horizontal lines from a start to an end date/time.
Along with a horizontal line, they can have titles, notes, annotations for
start/end dates.

The allowable fields of an interval (``type: interval``) are:

- ``start`` -- start date of the interval, must have either ``start`` or
  ``start_after``
- ``start_after`` -- name of another item in the timeline where this item will
  start immediately after the other item ends, must have either ``start`` or
  ``start_after``
- ``end`` -- end date of the interval, must have either ``end`` or ``duration``
- ``duration`` -- duration of the interval
- ``color`` -- color of the interval line
- ``title_color`` -- color field that controls the color of the interval title
- ``note_color`` -- color field that controls the color of the note text
- ``linewidth`` -- floating point value
- ``linestyle`` -- one of "solid", "dotted", "dashed", "dashdot", "loosely
  dotted", "dotted", "densely dotted", "long dash with offset", "loosely
  dashed", "dashed", "densely dashed", "loosely dashdotted", "dashdotted",
  "densely dashdotted", "dashdotdotted", "loosely dashdotdotted", or
  "densely dashdotdotted"
- ``location`` -- a floating point value in the range 0.0-1.0 where 0.0
  represents the bottom of the timeline and 1.0 represents the top
- ``annotation`` -- if "start" is in ``annotation`` the date of the start of the
  interval will be displayed, if "end" is in ``annotation`` the end of the
  interval will be displayed
- ``annotation_format``
- ``note`` -- note text
- ``title`` -- title text


Bands
=====

Bands are represented by vertical bands from a start to an end date/time.

Fields (``type: band``):

- ``start``
- ``start_after``
- ``end``
- ``duration``
- ``fillcolor``
- ``edgecolor``
- ``hatchcolor``
- ``title_color``
- ``note_color``
- ``linewidth``
- ``linestyle``
- ``location``
- ``annotation``
- ``annotation_format``
- ``title``
- ``note``


Lines
=====

Lines are vertical lines at a given date/time.

vertical line fields (``type: line``):

- ``date``
- ``color``
- ``title``


Events
======

Events are typically noting a particular date/time, but optionally can have an
end date/time. They are represented with a vertical line at the date/time
leading down to an title annotation.

Fields (``type: event``):

- ``date``
- ``end``
- ``color``
- ``title_color``
- ``note_color``
- ``location``
- ``top_location``
- ``wrap``
- ``title``
- ``note``


Plots
=====

Plots are displayed as a time series line plot.

Fields (``type: plot``)

- ``filename`` -- filename of JSON file containing a list of dictionaries; use
  ``xvar`` and ``yvar`` to specify the names of the fields of the dictionaries
  that provide the x-axis and y-axis values
- ``title``
- ``color`` -- color of plot, default "black"
- ``linewidth``
- ``xvar`` -- name of fields in JSON file that provide the x-axis values
- ``yvar`` -- name of fields in JSON file that provide the y-axis values
- ``yrange`` -- two values, specified by spaces, that provide the y-axis min and
  max values for the plot; the min value is scaled to ``location`` and the max
  value is scaled to ``top_location``
- ``location``
- ``top_location``
- ``date_format`` -- date format of ``strptime`` that indicates how to parse
  the field specified by ``xvar`` as date/times
- ``fontsize``

Numberings
==========

Numbering are a way to mark regular intervals with an integer value.

Fields (``type: numbering``):

- ``position``
- ``interval``
- ``fontsize``
- ``alignment``
- ``initial_value``
- ``start_date``
- ``end_date``


Values
======

Values are a way to display a given set of values on a regular interval.

(``type: value``)

- ``interval``
- ``value``
- ``location``
- ``rotation``
- ``fontsize``
- ``start_week``
