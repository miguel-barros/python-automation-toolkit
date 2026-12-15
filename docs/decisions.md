# Decision notes

**Zero dependencies.** Internal automation tends to run on whatever machine is available, in whatever state it's in. If a script needs half a dozen packages installed first, it won't run where it's needed. The standard library covers these three cases without any pain.

**Money in cents.** Adding up monetary values as floats accumulates error, and the report ends up off by a cent that nobody can explain. Integers in cents, formatted only when it's time to display them.

**Retry with an injectable sleep.** The `sleep` parameter exists so the tests don't actually wait. Without it, retry tests are either slow or they don't exist — and they usually end up being the second one.

**`unittest` instead of pytest here.** I like pytest, but it's a dependency. Since the point of this repo is to run anywhere, I stuck with what already ships with Python.
