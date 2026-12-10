//
// Test robustness about JS injection in different place
//
// This assume malicious document arrive to the frontend.
//

casper.notebook_test(function () {
    var messages = [];
    this.on('remote.alert', function (msg) {
        messages.push(msg);
    });

    this.evaluate(function () {
        var cell = IPython.notebook.get_cell(0);
        var json = cell.toJSON();
        json.execution_count = "<script> alert('hello from input prompts !')</script>";
        cell.fromJSON(json);
    });

    this.then(function () {
        this.test.assert(messages.length == 0, "Captured log message from script tag injection !");
    });

    // `rendered` is not an nbformat field, so it only ever reaches us from a
    // document the current user did not write.
    this.evaluate(function () {
        var cell = IPython.notebook.insert_cell_at_index('markdown', 0);
        var json = cell.toJSON();
        json.source = 'some markdown';
        json.rendered = "<img src=x onerror=\"alert('hello from rendered !')\">" +
                        "<script>alert('hello from rendered !')</script>";
        cell.fromJSON(json);
    });

    this.then(function () {
        this.test.assert(messages.length == 0, "Captured log message from cell.rendered injection !");
    });
});
