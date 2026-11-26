# Learning notes

## `__post_init__` in dataclasses

A `@dataclass` generates `__init__` from the declared fields. If you write your own
`__init__`, you lose that generated one. To run extra setup after the fields are
assigned, define `__post_init__`. The generated `__init__` calls it automatically.

```python
@dataclass
class Ex1Reader:
    location: str
    delimiter: str = " "
    rows: list[list[str]] = field(init=False, repr=False)  # not a constructor arg

    def __post_init__(self):
        with open(self.location, newline="") as f:
            self.rows = list(csv.reader(f, delimiter=self.delimiter))
```

Used in: `ex1_reader.py`

**Coming from Ruby:** the closest equivalent is overriding `initialize` in a `Struct`
and calling `super` first:

```ruby
Ex1Reader = Struct.new(:location, :delimiter) do
  attr_reader :rows

  def initialize(location, delimiter = " ")
    super
    @rows = File.readlines(location).map { |l| l.split(delimiter) }
  end
end
```

The difference is that in Python you don't override the constructor or call `super`.
You add a hook that runs after it. `field(init=False)` declares an attribute that is
computed, so it isn't a constructor argument. Ruby has no direct equivalent: there you
just set an instance variable.
