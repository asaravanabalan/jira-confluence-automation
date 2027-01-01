
function Send-Response($response) {
    $json = ConvertTo-Json -InputObject $response -Depth 20 -Compress
    [Console]::Out.WriteLine($json)
}

$tools = @(
    @{
        name = "echo"
        description = "Returns the supplied text."
        inputSchema = @{
            type = "object"
            properties = @{
                text = @{ type = "string"; description = "Text to echo" }
            }
            required = @("text")
        }
    },
    @{
        name = "get_time"
        description = "Returns the current UTC timestamp."
        inputSchema = @{
            type = "object"
            properties = @{}
        }
    },
    @{
        name = "calculate"
        description = "Performs basic arithmetic."
        inputSchema = @{
            type = "object"
            properties = @{
                operation = @{
                    type = "string"
                    enum = @("add", "subtract", "multiply", "divide")
                }
                a = @{ type = "number" }
                b = @{ type = "number" }
            }
            required = @("operation", "a", "b")
        }
    }
)

while ($null -ne ($line = [Console]::In.ReadLine())) {
    try {
        $message = $line | ConvertFrom-Json

        switch ($message.method) {
            "initialize" {
                Send-Response @{
                    jsonrpc = "2.0"
                    id = $message.id
                    result = @{
                        protocolVersion = $message.params.protocolVersion
                        capabilities = @{ tools = @{} }
                        serverInfo = @{
                            name = "echo-windows"
                            version = "1.0.0"
                        }
                    }
                }
            }

            "notifications/initialized" {
                # Notifications do not require a response.
            }

            "ping" {
                Send-Response @{
                    jsonrpc = "2.0"
                    id = $message.id
                    result = @{}
                }
            }

            "tools/list" {
                Send-Response @{
                    jsonrpc = "2.0"
                    id = $message.id
                    result = @{ tools = $tools }
                }
            }

            "tools/call" {
                $name = $message.params.name
                $args = $message.params.arguments

                switch ($name) {
                    "echo" {
                        $output = [string]$args.text
                    }

                    "get_time" {
                        $output = [DateTimeOffset]::UtcNow.ToString("o")
                    }

                    "calculate" {
                        $a = [double]$args.a
                        $b = [double]$args.b

                        switch ($args.operation) {
                            "add"      { $output = $a + $b }
                            "subtract" { $output = $a - $b }
                            "multiply" { $output = $a * $b }
                            "divide" {
                                if ($b -eq 0) {
                                    throw "Division by zero is not allowed."
                                }
                                $output = $a / $b
                            }
                            default {
                                throw "Unsupported arithmetic operation."
                            }
                        }
                    }

                    default {
                        throw "Unknown tool: $name"
                    }
                }

                Send-Response @{
                    jsonrpc = "2.0"
                    id = $message.id
                    result = @{
                        content = @(
                            @{
                                type = "text"
                                text = [string]$output
                            }
                        )
                    }
                }
            }

            default {
                if ($null -ne $message.id) {
                    Send-Response @{
                        jsonrpc = "2.0"
                        id = $message.id
                        error = @{
                            code = -32601
                            message = "Method not found."
                        }
                    }
                }
            }
        }
    }
    catch {
        [Console]::Error.WriteLine($_.Exception.Message)

        if ($null -ne $message.id) {
            Send-Response @{
                jsonrpc = "2.0"
                id = $message.id
                error = @{
                    code = -32603
                    message = $_.Exception.Message
                }
            }
        }
    }
}
